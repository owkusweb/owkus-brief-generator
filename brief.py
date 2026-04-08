#!/usr/bin/env python3
"""
Owkus Content Brief Generator - Generate SEO content briefs for any topic.

Built by Owkus Web Solutions (https://owkus.net)
License: MIT
"""

import os
import sys
import argparse
from datetime import datetime


CONTENT_TYPES = {
    "guide": {"min_words": 2000, "max_words": 3000, "label": "Long-form Guide"},
    "listicle": {"min_words": 1500, "max_words": 2500, "label": "Listicle"},
    "comparison": {"min_words": 1800, "max_words": 2800, "label": "Comparison"},
    "definition": {"min_words": 800, "max_words": 1500, "label": "Definition / What Is"},
    "tutorial": {"min_words": 1500, "max_words": 2500, "label": "Step-by-Step Tutorial"},
}

QUESTION_PREFIXES = ["what is", "how to", "why", "when to", "where to", "which", "best"]

MODIFIERS_BY_TYPE = {
    "guide": ["complete guide", "ultimate guide", "beginner guide", "2026"],
    "listicle": ["best", "top 10", "essential", "must-know"],
    "comparison": ["vs", "alternatives", "comparison", "versus"],
    "definition": ["what is", "meaning", "definition", "explained"],
    "tutorial": ["how to", "step by step", "tutorial", "walkthrough"],
}


def generate_keyword_variations(keyword, content_type):
    """Generate keyword variations for the brief."""
    variations = set()
    variations.add(keyword)

    if keyword.endswith("s"):
        variations.add(keyword[:-1])
    else:
        variations.add(keyword + "s")

    for q in QUESTION_PREFIXES:
        variations.add(f"{q} {keyword}")

    for mod in MODIFIERS_BY_TYPE.get(content_type, []):
        variations.add(f"{mod} {keyword}")
        variations.add(f"{keyword} {mod}")

    return sorted(variations)[:12]


def generate_title(keyword, content_type):
    """Generate an SEO-optimized title under 60 chars."""
    templates = {
        "guide": f"The Complete Guide to {keyword.title()} (2026)",
        "listicle": f"Top 10 {keyword.title()} Tips for 2026",
        "comparison": f"{keyword.title()}: Complete Comparison Guide",
        "definition": f"What Is {keyword.title()}? A Simple Explanation",
        "tutorial": f"How to {keyword.title()}: Step-by-Step Tutorial",
    }
    title = templates.get(content_type, f"The Complete Guide to {keyword.title()}")
    if len(title) > 60:
        title = title[:57] + "..."
    return title


def generate_meta_description(keyword, content_type):
    """Generate meta description under 155 chars."""
    templates = {
        "guide": f"Learn everything about {keyword} in this complete 2026 guide. Expert tips, best practices, and actionable strategies you can use today.",
        "listicle": f"Discover the top {keyword} tips and tricks. Curated list of proven techniques that deliver real results in 2026.",
        "comparison": f"Compare the best {keyword} options. In-depth analysis of features, pricing, and performance to help you choose.",
        "definition": f"Wondering what {keyword} means? Get a clear, simple explanation with real-world examples and use cases.",
        "tutorial": f"Step-by-step tutorial on {keyword}. Follow our proven process to get results, even if you're a complete beginner.",
    }
    desc = templates.get(content_type, templates["guide"])
    if len(desc) > 155:
        desc = desc[:152] + "..."
    return desc


def generate_outline(keyword, content_type):
    """Generate H2/H3 outline based on content type."""
    outlines = {
        "guide": [
            (f"What Is {keyword.title()}?", ["Core definition", "Why it matters", "Common misconceptions"]),
            (f"Benefits of {keyword.title()}", ["Business impact", "Personal benefits", "Long-term value"]),
            (f"How {keyword.title()} Works", ["The fundamentals", "Key components", "Process overview"]),
            (f"Getting Started with {keyword.title()}", ["Prerequisites", "First steps", "Common pitfalls"]),
            (f"Best Practices for {keyword.title()}", ["Industry standards", "Expert tips", "What to avoid"]),
            (f"Advanced {keyword.title()} Strategies", ["Pro techniques", "Optimization tips", "Scaling up"]),
            (f"Tools and Resources", ["Free tools", "Paid options", "Recommended reading"]),
            ("Frequently Asked Questions", ["Common questions", "Troubleshooting", "Next steps"]),
        ],
        "listicle": [
            (f"Why {keyword.title()} Matters", ["The problem", "Why solutions matter", "What to expect"]),
            (f"Top {keyword.title()} Tips", ["Tip 1-3", "Tip 4-6", "Tip 7-10"]),
            ("Bonus Tips", ["Pro tip 1", "Pro tip 2", "Hidden gem"]),
            ("Quick Comparison", ["Best for beginners", "Best for advanced", "Best free option"]),
            ("Conclusion and Next Steps", ["Summary", "Action plan", "Further reading"]),
        ],
        "comparison": [
            ("Quick Comparison Table", ["Feature comparison", "Price comparison", "Use case fit"]),
            ("Option A: Detailed Review", ["Pros", "Cons", "Best for"]),
            ("Option B: Detailed Review", ["Pros", "Cons", "Best for"]),
            ("Head-to-Head Comparison", ["Performance", "Features", "Pricing"]),
            ("Which Should You Choose?", ["For beginners", "For pros", "For budget users"]),
            ("Final Verdict", ["Winner", "Runner-up", "Honorable mention"]),
        ],
        "definition": [
            (f"What Is {keyword.title()}?", ["Simple definition", "Technical definition", "Examples"]),
            (f"Why {keyword.title()} Matters", ["Impact", "Use cases", "Industry relevance"]),
            (f"How {keyword.title()} Works", ["Basic mechanics", "Real-world example", "Common variations"]),
            ("Related Concepts", ["Similar terms", "Differences", "How they connect"]),
            ("Learning More", ["Recommended resources", "Next topics", "Expert sources"]),
        ],
        "tutorial": [
            ("Before You Start", ["Prerequisites", "Tools needed", "Time required"]),
            ("Step 1: Setup", ["Initial configuration", "Account creation", "First login"]),
            ("Step 2: Configuration", ["Basic settings", "Advanced options", "Testing"]),
            ("Step 3: Implementation", ["Core implementation", "Validation", "Common errors"]),
            ("Step 4: Verification", ["Testing your work", "Troubleshooting", "Quality checks"]),
            ("Step 5: Optimization", ["Performance tuning", "Best practices", "Scaling"]),
            ("Conclusion", ["What you accomplished", "Next steps", "Further learning"]),
        ],
    }
    return outlines.get(content_type, outlines["guide"])


def generate_brief(keyword, content_type, target_words):
    """Generate the full content brief in Markdown."""
    type_info = CONTENT_TYPES.get(content_type, CONTENT_TYPES["guide"])
    if not target_words:
        target_words = (type_info["min_words"] + type_info["max_words"]) // 2

    keywords = generate_keyword_variations(keyword, content_type)
    title = generate_title(keyword, content_type)
    meta = generate_meta_description(keyword, content_type)
    outline = generate_outline(keyword, content_type)

    date = datetime.now().strftime("%Y-%m-%d")

    brief = f"# Content Brief: {keyword.title()}\n\n"
    brief += f"**Generated:** {date}\n"
    brief += f"**Content Type:** {type_info['label']}\n"
    brief += f"**Target Word Count:** {target_words} words\n"
    brief += f"**Tool:** Owkus Brief Generator (https://owkus.net)\n\n"
    brief += "---\n\n"

    brief += "## SEO Targeting\n\n"
    brief += f"**Primary Keyword:** {keyword}\n\n"
    brief += "**Keyword Variations:**\n"
    for kw in keywords:
        brief += f"- {kw}\n"
    brief += "\n"

    brief += "## Suggested Title\n\n"
    brief += f"{title} ({len(title)} chars)\n\n"

    brief += "## Suggested Meta Description\n\n"
    brief += f"{meta} ({len(meta)} chars)\n\n"

    brief += "## Outline\n\n"
    for i, (h2, h3s) in enumerate(outline, 1):
        brief += f"### {i}. {h2}\n\n"
        for h3 in h3s:
            brief += f"- {h3}\n"
        brief += "\n"

    brief += "## Internal Linking Suggestions\n\n"
    brief += f"- Link to your pillar page on {keyword.split()[0] if ' ' in keyword else keyword}\n"
    brief += "- Link to 2-3 supporting articles in the same topic cluster\n"
    brief += "- Link to your service or product page (if relevant)\n\n"

    brief += "## Schema Markup\n\n"
    if content_type == "tutorial":
        brief += "- HowTo schema (recommended)\n"
    elif content_type == "definition":
        brief += "- DefinedTerm schema\n"
    elif content_type == "listicle":
        brief += "- ItemList schema\n"
    else:
        brief += "- Article schema (recommended)\n"
    brief += "- BreadcrumbList schema (always)\n"
    brief += "- FAQPage schema (if including FAQs)\n\n"

    brief += "---\n\n"
    brief += "*Generated by Owkus Brief Generator. Need a complete SEO content strategy? Visit https://owkus.net*\n"

    return brief


def main():
    parser = argparse.ArgumentParser(description="Owkus Content Brief Generator")
    parser.add_argument("keyword", help="Target keyword for the content brief")
    parser.add_argument("--type", default="guide", choices=list(CONTENT_TYPES.keys()),
                        help="Content type (default: guide)")
    parser.add_argument("--words", type=int, default=None,
                        help="Target word count (default: auto)")
    parser.add_argument("--output", default=None, help="Output file path")
    args = parser.parse_args()

    print(f"Generating brief for: {args.keyword}")
    print(f"Content type: {args.type}")

    brief = generate_brief(args.keyword, args.type, args.words)

    output_path = args.output
    if not output_path:
        os.makedirs("briefs", exist_ok=True)
        slug = args.keyword.lower().replace(" ", "-")
        output_path = f"briefs/{slug}.md"

    with open(output_path, "w") as f:
        f.write(brief)

    print(f"Brief saved to {output_path}")


if __name__ == "__main__":
    main()
