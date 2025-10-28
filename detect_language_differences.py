#!/usr/bin/env python3
"""
Script to detect differences between translation files across languages.
This will show which keys exist in some languages but not others.
"""

import json
import os
from pathlib import Path
from collections import defaultdict

def load_translation_file(file_path):
    """Load a translation JSON file and flatten the keys."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return flatten_dict(data)
    except Exception as e:
        print(f"❌ Error loading {file_path}: {e}")
        return {}

def flatten_dict(d, parent_key='', sep='.'):
    """Flatten a nested dictionary."""
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def analyze_language_differences():
    """Analyze differences between language files."""
    frontend_path = Path("frontend/web/public/locales")
    
    if not frontend_path.exists():
        print(f"❌ Frontend path not found: {frontend_path}")
        return
    
    languages = ['en', 'fr', 'ar']
    namespaces = ['auth', 'common', 'countries', 'dashboard', 'errors', 
                 'home', 'navigation', 'profile', 'settings', 'websockets']
    
    # Store all keys for each language and namespace
    language_data = defaultdict(lambda: defaultdict(dict))
    
    print("🔍 Loading translation files...")
    print("=" * 60)
    
    # Load all translation files
    for lang in languages:
        for namespace in namespaces:
            file_path = frontend_path / lang / f"{namespace}.json"
            if file_path.exists():
                keys = load_translation_file(file_path)
                language_data[lang][namespace] = keys
                print(f"📄 {namespace}.json ({lang}): {len(keys)} keys")
            else:
                print(f"❌ Missing: {namespace}.json ({lang})")
    
    print("\n🔎 ANALYZING DIFFERENCES...")
    print("=" * 60)
    
    # Analyze differences by namespace
    for namespace in namespaces:
        print(f"\n📋 {namespace.upper()} NAMESPACE:")
        print("-" * 40)
        
        # Get all unique keys across all languages for this namespace
        all_keys = set()
        for lang in languages:
            if namespace in language_data[lang]:
                all_keys.update(language_data[lang][namespace].keys())
        
        # Check which keys are missing in which languages
        missing_keys = defaultdict(list)
        key_counts = {}
        
        for lang in languages:
            lang_keys = set(language_data[lang][namespace].keys()) if namespace in language_data[lang] else set()
            key_counts[lang] = len(lang_keys)
            
            for key in all_keys:
                if key not in lang_keys:
                    missing_keys[lang].append(key)
        
        # Display counts
        print(f"  📊 Key counts: EN={key_counts.get('en', 0)}, FR={key_counts.get('fr', 0)}, AR={key_counts.get('ar', 0)}")
        
        # Show missing keys
        for lang in languages:
            if missing_keys[lang]:
                print(f"  ❌ Missing in {lang.upper()}: {len(missing_keys[lang])} keys")
                for key in sorted(missing_keys[lang][:5]):  # Show first 5
                    print(f"     • {key}")
                if len(missing_keys[lang]) > 5:
                    print(f"     ... and {len(missing_keys[lang]) - 5} more")
        
        # Show keys that exist in all languages
        common_keys = set()
        if all(namespace in language_data[lang] for lang in languages):
            common_keys = set(language_data['en'][namespace].keys())
            for lang in languages[1:]:
                common_keys &= set(language_data[lang][namespace].keys())
        
        unique_keys = defaultdict(list)
        for lang in languages:
            if namespace in language_data[lang]:
                lang_keys = set(language_data[lang][namespace].keys())
                other_langs_keys = set()
                for other_lang in languages:
                    if other_lang != lang and namespace in language_data[other_lang]:
                        other_langs_keys.update(language_data[other_lang][namespace].keys())
                
                unique_to_lang = lang_keys - other_langs_keys
                if unique_to_lang:
                    unique_keys[lang] = list(unique_to_lang)
        
        for lang, keys in unique_keys.items():
            if keys:
                print(f"  ✨ Unique to {lang.upper()}: {len(keys)} keys")
                for key in sorted(keys[:3]):
                    print(f"     • {key}")
                if len(keys) > 3:
                    print(f"     ... and {len(keys) - 3} more")
    
    print("\n📈 SUMMARY BY LANGUAGE:")
    print("=" * 60)
    
    total_keys = {}
    for lang in languages:
        total = 0
        for namespace in namespaces:
            if namespace in language_data[lang]:
                total += len(language_data[lang][namespace])
        total_keys[lang] = total
        print(f"  {lang.upper()}: {total:,} keys")
    
    # Find the differences
    max_keys = max(total_keys.values())
    min_keys = min(total_keys.values())
    
    print(f"\n🔍 DIFFERENCE ANALYSIS:")
    print("=" * 60)
    print(f"  Highest: {max_keys:,} keys")
    print(f"  Lowest: {min_keys:,} keys")
    print(f"  Difference: {max_keys - min_keys:,} keys")
    
    for lang in languages:
        diff = total_keys[lang] - min_keys
        if diff > 0:
            print(f"  {lang.upper()} has {diff} more keys than the smallest")

if __name__ == "__main__":
    analyze_language_differences()