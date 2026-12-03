from argparse import ArgumentParser
import json
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def tagged_url(page, campaign, platform, post_id):
    parts = urlsplit(page)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        raise ValueError("the source URL must be an absolute HTTP(S) URL")
    tracking = dict(utm_source=platform, utm_medium="social", utm_campaign=campaign, utm_content=post_id)
    values = [(key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True) if key not in tracking]
    return urlunsplit(parts._replace(query=urlencode(values + list(tracking.items()))))


def prepare(source, brief):
    claims = brief["approved_excerpts"]
    if not claims or any(not excerpt.strip() or excerpt not in source for excerpt in claims.values()):
        raise ValueError("an approved excerpt is blank or absent from the source")
    drafts = []
    used_ids = set()
    for channel in brief["channels"]:
        post_id = channel["id"]
        if not post_id or post_id in used_ids:
            raise ValueError("post IDs must be unique and nonempty")
        used_ids.add(post_id)
        excerpts = [claims[key] for key in channel["excerpts"]]
        if not excerpts:
            raise ValueError(f"{post_id}: supply at least one approved excerpt")
        style = channel["format"]
        if style == "carousel":
            text = "\n".join(f"Slide {i}: {excerpt}" for i, excerpt in enumerate(excerpts, 1))
        elif style == "video":
            text = "\n".join(f"Beat {i}: {excerpt}" for i, excerpt in enumerate(excerpts, 1))
        elif style == "post":
            text = "\n\n".join(excerpts)
        else:
            raise ValueError(f"{post_id}: unknown format {style}")
        if len(text) > channel["max_characters"]:
            raise ValueError(f"{post_id}: {len(text)} characters exceeds the brief's {channel['max_characters']}")
        url = tagged_url(brief["page"], brief["campaign"], channel["platform"], post_id)
        drafts.append((channel, text, url))
    return drafts


def main():
    parser = ArgumentParser(description="Build channel drafts from reviewed excerpts and format limits.")
    parser.add_argument("article", type=Path)
    parser.add_argument("brief", type=Path)
    args = parser.parse_args()
    try:
        source = args.article.read_text(encoding="utf-8-sig")
        brief = json.loads(args.brief.read_text(encoding="utf-8-sig"))
        drafts = prepare(source, brief)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(2, f"Input error: {error}\n")
    for channel, text, url in drafts:
        print(f"{channel['id']} | {channel['label']} | {channel['format']} | {len(text)}/{channel['max_characters']} characters")
        print(text)
        print(f"Link ({channel['placement']}): {url}\n")
    print(f"Prepared {len(drafts)} drafts. Counts exclude separate links. Ready for editorial review.")


if __name__ == "__main__":
    main()
