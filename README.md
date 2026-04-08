# Owkus Content Brief Generator

Generate structured SEO content briefs for any topic. Outputs a Markdown brief with suggested H2/H3 headings, target keyword variations, word count guidance, and an outline ready for writers.

Built and maintained by [Owkus Web Solutions](https://owkus.net) — WordPress Performance Engineering and Technical SEO.

## Why Use This

Most SEO tools generate content briefs that cost $30-100 per brief. This is the free, scriptable alternative we built for our internal pharma and ecommerce SEO work. It analyzes a target keyword and produces a publication-ready brief in seconds.

## Features

- Keyword variation generator (singular/plural, question forms, modifiers)
- H2/H3 heading suggestions based on search intent classification
- Word count recommendations by content type
- Internal linking suggestions
- Markdown output ready to paste into Google Docs or WordPress
- Zero API keys required - runs entirely offline

## Installation

    git clone https://github.com/owkusweb/owkus-brief-generator.git
    cd owkus-brief-generator
    pip install -r requirements.txt

## Usage

Basic usage:

    python brief.py "wordpress speed optimization"

With content type:

    python brief.py "wordpress speed optimization" --type guide

With target word count:

    python brief.py "wordpress speed optimization" --type guide --words 2500

Output is saved to `briefs/wordpress-speed-optimization.md`.

## Content Types

- `guide` - Long-form how-to (2000-3000 words)
- `listicle` - List article (1500-2500 words)
- `comparison` - Versus/comparison (1800-2800 words)
- `definition` - What is X (800-1500 words)
- `tutorial` - Step-by-step (1500-2500 words)

## Sample Output

The generated brief includes:

- Primary keyword and 8-12 variations
- Suggested title (60 char limit)
- Suggested meta description (155 char limit)
- 5-8 H2 sections with 2-4 H3 subsections each
- Target word count and reading level
- Internal linking suggestions
- Schema markup recommendations

## Why We Built This

We write 20-40 SEO content briefs per month for our pharma and ecommerce clients at Owkus Web Solutions. Existing SaaS tools were either too expensive at scale or produced generic briefs that needed heavy editing. This tool encodes the brief structure that has worked for our highest-ranking client articles.

Our production brief generator is more advanced - it pulls SERP data, analyzes top-ranking competitors, and integrates with our WordPress publishing pipeline. This open-source version is the foundation.

If you need a complete content marketing setup for your WordPress site, [request a free consultation from us](https://owkus.net).

## Contributing

Pull requests welcome. Open an issue to discuss major changes first.

## License

MIT - see LICENSE

## Built By

[**Owkus Web Solutions**](https://owkus.net) - WordPress Performance Engineering and Technical SEO based in Guwahati, India. We help ecommerce and pharma brands hit PageSpeed scores of 95-100 and rank for high-intent keywords.
