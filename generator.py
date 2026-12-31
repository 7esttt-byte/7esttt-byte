#!/usr/bin/env python3
"""
GitHub Profile Generator — CLI
"""

import argparse
import sys
import os
from generator import BadgeGenerator, StatsGenerator, TemplateManager, AnimationGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Generate GitHub Profile README",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python generator.py --username johndoe --template developer
  python generator.py --username johndoe --template full --theme radical
  python generator.py --list-templates
        """
    )

    parser.add_argument('--username', '-u', required=True, help='GitHub username')
    parser.add_argument('--template', '-t', default='developer', help='Template name')
    parser.add_argument('--theme', default='default', help='Color theme')
    parser.add_argument('--name', '-n', help='Your name')
    parser.add_argument('--bio', '-b', help='Your bio')
    parser.add_argument('--output', '-o', default='profile/README.md', help='Output file')
    parser.add_argument('--list-templates', action='store_true', help='List available templates')

    args = parser.parse_args()

    if args.list_templates:
        tm = TemplateManager(args.username)
        print("Available templates:")
        for name, desc in tm.list_templates().items():
            print(f"  {name:15} - {desc}")
        return

    # Generate profile
    print(f"Generating profile for {args.username}...")

    tm = TemplateManager(args.username)

    profile = tm.render(
        args.template,
        name=args.name or args.username,
        bio=args.bio or "Developer",
        theme=args.theme
    )

    # Save to file
    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(profile)

    print(f"✅ Profile saved to: {args.output}")
    print(f"📋 Template: {args.template}")
    print(f"🎨 Theme: {args.theme}")


if __name__ == '__main__':
    main()
