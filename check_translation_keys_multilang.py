#!/usr/bin/env python3
"""
Complete script to check for unused translation keys with all features:
- Platform support (web/mobile) with separate translation files and code directories
- Multi-language support (EN, FR, AR)
- File filtering (include/exclude)
- Detects both t() and getTranslation() patterns
- Only checks leaf keys (actual translatable strings), not parent groups
- Comprehensive reporting and statistics

Usage examples:
  python check_translation_keys_multilang.py --platform web --languages en fr ar
  python check_translation_keys_multilang.py --platform mobile --languages en --exclude websockets countries
  python check_translation_keys_multilang.py --platform web --include auth profile --languages fr
"""

import json
import os
import re
import argparse
from pathlib import Path
from typing import Dict, List, Set, Any
from collections import defaultdict

def find_all_json_files(base_path: str, platform: str, include_files: List[str] = None, exclude_files: List[str] = None, languages: List[str] = ['en']) -> List[str]:
    """Find all JSON translation files with filtering options for specific platform."""
    json_files = []
    frontend_path = Path(base_path) / "frontend"
    
    # Determine the locales path based on platform
    if platform == "web":
        locales_base_path = frontend_path / "web" / "public" / "locales"
    elif platform == "mobile":
        locales_base_path = frontend_path / "mobile" / "src" / "i18n" / "locales"
    else:
        raise ValueError(f"Unsupported platform: {platform}. Use 'web' or 'mobile'.")
    
    if not locales_base_path.exists():
        print(f"❌ Locales path not found: {locales_base_path}")
        return []
    
    for root, dirs, files in os.walk(locales_base_path):
        for file in files:
            if file.endswith('.json'):
                # Check if this directory matches any of the specified languages
                path_parts = Path(root).parts
                if any(lang in path_parts for lang in languages):
                    filename_stem = Path(file).stem
                    
                    # Apply include filter
                    if include_files:
                        if filename_stem not in include_files:
                            continue
                    
                    # Apply exclude filter
                    if exclude_files:
                        if filename_stem in exclude_files:
                            continue
                    
                    json_files.append(os.path.join(root, file))
    
    return json_files

def extract_keys_from_json(file_path: str) -> Set[str]:
    """Extract all translation keys from a JSON file."""
    keys = set()
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Get namespace from filename
        filename = Path(file_path).stem
        
        def extract_nested_keys(obj: Any, current_prefix: str = ""):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    full_key = f"{current_prefix}.{key}" if current_prefix else key
                    
                    # ONLY add keys that have STRING values (leaf keys), not objects
                    if isinstance(value, str):
                        namespaced_key = f"{filename}:{full_key}"
                        keys.add(namespaced_key)
                    elif isinstance(value, dict):
                        # Continue recursion for nested objects
                        extract_nested_keys(value, full_key)
        
        extract_nested_keys(data)
        
        return keys
    
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return set()

def find_all_code_files(base_path: str, platform: str) -> List[str]:
    """Find all TypeScript/JavaScript files for the specified platform."""
    code_files = []
    frontend_path = Path(base_path) / "frontend"
    
    # Determine the code path based on platform
    if platform == "web":
        platform_path = frontend_path / "web" / "src"
    elif platform == "mobile":
        platform_path = frontend_path / "mobile" / "src"
    else:
        raise ValueError(f"Unsupported platform: {platform}. Use 'web' or 'mobile'.")
    
    if not platform_path.exists():
        print(f"❌ Platform source path not found: {platform_path}")
        return []
    
    extensions = ['.tsx', '.ts', '.jsx', '.js']
    
    for root, dirs, files in os.walk(platform_path):
        # Skip node_modules, build directories, and test files for this analysis
        dirs[:] = [d for d in dirs if d not in ['node_modules', 'build', 'dist', '.git', '__pycache__']]
        
        for file in files:
            if any(file.endswith(ext) for ext in extensions) and not file.endswith('.test.tsx') and not file.endswith('.test.ts'):
                code_files.append(os.path.join(root, file))
    
    return code_files

def extract_used_keys_from_code(file_path: str) -> Set[str]:
    """Extract translation keys used in code files."""
    used_keys = set()
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # More comprehensive patterns to match translation calls
        patterns = [
            r"t\s*\(\s*['\"]([^'\"]+)['\"]",  # Basic t('key') pattern
            r"t\s*\(\s*`([^`]+)`",  # Template literals t(`key`)
            r"getTranslation\s*\(\s*['\"]([^'\"]+)['\"]",  # getTranslation('key') pattern
            r"getTranslation\s*\(\s*`([^`]+)`",  # getTranslation(`key`) pattern
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, content, re.MULTILINE | re.DOTALL)
            for match in matches:
                # Clean up the key (remove any parameters after commas)
                key = match.split(',')[0].strip()
                # Remove any template literal variables
                key = re.sub(r'\$\{[^}]+\}', '', key)
                key = key.strip()
                
                if key:
                    # Handle both namespaced and non-namespaced keys
                    if ':' in key:
                        # Already namespaced (e.g., 'auth:login.title')
                        used_keys.add(key)
                    else:
                        # Non-namespaced key (e.g., 'messages.login_failed')
                        # We need to try all possible namespaces since we don't know the context
                        # This is a limitation but necessary for accurate detection
                        possible_namespaces = ['auth', 'common', 'dashboard', 'errors', 'home', 'navigation', 'profile', 'settings', 'websockets', 'countries']
                        for namespace in possible_namespaces:
                            namespaced_key = f"{namespace}:{key}"
                            used_keys.add(namespaced_key)
        
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
    
    return used_keys

def analyze_translation_usage(base_path: str, platform: str, include_files: List[str] = None, exclude_files: List[str] = None, languages: List[str] = ['en'], show_detailed: bool = True):
    """Analyze which translation keys are unused for the specified platform."""
    print("🔍 Analyzing translation key usage...")
    print("=" * 60)
    print(f"🖥️  Platform: {platform.upper()}")
    print(f"📍 Languages to check: {', '.join(languages)}")
    if include_files:
        print(f"📥 Including only: {', '.join(include_files)}")
    if exclude_files:
        print(f"📤 Excluding: {', '.join(exclude_files)}")
    print("=" * 60)
    
    # Find all JSON translation files for the specified platform
    json_files = find_all_json_files(base_path, platform, include_files, exclude_files, languages)
    print(f"Found {len(json_files)} translation files")
    
    # Extract all translation keys
    all_keys = set()
    keys_by_namespace = defaultdict(set)
    keys_by_language = defaultdict(set)
    
    for json_file in json_files:
        file_keys = extract_keys_from_json(json_file)
        all_keys.update(file_keys)
        
        # Group by namespace and language
        namespace = Path(json_file).stem
        language = None
        path_parts = Path(json_file).parts
        for lang in ['en', 'fr', 'ar']:
            if lang in path_parts:
                language = lang
                break
        
        for key in file_keys:
            keys_by_namespace[namespace].add(key)
            if language:
                keys_by_language[language].add(key)
        
        print(f"  📄 {Path(json_file).name} ({language}): {len(file_keys)} keys")
    
    print(f"\n📊 Total translation keys found: {len(all_keys)}")
    
    # Show breakdown by language
    if len(languages) > 1:
        print(f"\n📋 Keys by language:")
        for lang in languages:
            count = len(keys_by_language[lang])
            print(f"  {lang.upper()}: {count} keys")
    
    # Find all code files for the specified platform
    code_files = find_all_code_files(base_path, platform)
    print(f"📁 Found {len(code_files)} code files")
    
    # Extract used keys from code
    used_keys = set()
    for code_file in code_files:
        file_used_keys = extract_used_keys_from_code(code_file)
        used_keys.update(file_used_keys)
    
    print(f"🔑 Total keys used in code: {len(used_keys)}")
    
    # Find intersection: keys that are both used in code AND exist in translation files
    valid_used_keys = used_keys & all_keys
    print(f"🎯 Valid keys (used AND exist in translations): {len(valid_used_keys)}")
    
    # Find unused keys (exist in translations but not used in code)
    unused_keys = all_keys - used_keys
    
    # Find orphaned keys (used in code but don't exist in translations)
    orphaned_keys = used_keys - all_keys
    if orphaned_keys:
        print(f"⚠️  Orphaned keys (used in code but missing from translations): {len(orphaned_keys)}")
    
    print(f"\n🚨 Unused translation keys: {len(unused_keys)}")
    print("=" * 60)
    
    if show_detailed and unused_keys:
        # Group unused keys by namespace
        unused_by_namespace = defaultdict(list)
        for key in unused_keys:
            if ':' in key:
                namespace, key_part = key.split(':', 1)
                unused_by_namespace[namespace].append(key_part)
        
        for namespace, keys in sorted(unused_by_namespace.items()):
            print(f"\n📋 {namespace.upper()} ({len(keys)} unused keys):")
            for key in sorted(keys)[:10]:  # Show only first 10 to avoid too much output
                print(f"  • {key}")
            if len(keys) > 10:
                print(f"  ... and {len(keys) - 10} more")
    
    # Show some used keys for verification
    if valid_used_keys:
        print(f"\n✅ Sample of valid used keys (verification):")
        print("=" * 60)
        sample_used = [key for key in sorted(valid_used_keys) if ':' in key][:15]
        for key in sample_used:
            print(f"  ✓ {key}")
    
    # Summary by namespace
    print(f"\n📈 USAGE BY NAMESPACE:")
    print("=" * 60)
    for namespace in sorted(keys_by_namespace.keys()):
        total_in_namespace = len(keys_by_namespace[namespace])
        used_in_namespace = len([k for k in valid_used_keys if k.startswith(f"{namespace}:")])
        unused_in_namespace = total_in_namespace - used_in_namespace
        usage_rate = (used_in_namespace / total_in_namespace) * 100 if total_in_namespace > 0 else 0
        
        print(f"  {namespace.upper():12}: {used_in_namespace:3}/{total_in_namespace:3} used ({usage_rate:5.1f}%) - {unused_in_namespace:3} unused")
    
    # Overall summary
    usage_rate = (len(valid_used_keys) / len(all_keys)) * 100 if all_keys else 0
    print(f"\n📈 OVERALL SUMMARY:")
    print(f"  Total keys: {len(all_keys)}")
    print(f"  Used keys: {len(valid_used_keys)}")
    print(f"  Unused keys: {len(unused_keys)}")
    print(f"  Usage rate: {usage_rate:.1f}%")

def main():
    parser = argparse.ArgumentParser(description='Analyze translation key usage with filtering options')
    parser.add_argument('--platform', required=True, choices=['web', 'mobile'], 
                       help='Platform to analyze (required): web or mobile')
    parser.add_argument('--include', nargs='+', help='Include only these files (e.g., --include common auth)')
    parser.add_argument('--exclude', nargs='+', help='Exclude these files (e.g., --exclude websockets countries)')
    parser.add_argument('--languages', nargs='+', default=['en'], choices=['en', 'fr', 'ar'], 
                       help='Languages to check (default: en only)')
    parser.add_argument('--no-details', action='store_true', help='Hide detailed unused key lists')
    
    args = parser.parse_args()
    
    base_path = os.path.dirname(os.path.abspath(__file__))
    analyze_translation_usage(base_path, args.platform, args.include, args.exclude, args.languages, not args.no_details)

if __name__ == "__main__":
    main()