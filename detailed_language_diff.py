#!/usr/bin/env python3
"""
Detailed analysis of specific key differences between languages.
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

def detailed_difference_analysis():
    """Show exact key differences between languages."""
    frontend_path = Path("frontend/web/public/locales")
    
    languages = ['en', 'fr', 'ar']
    namespaces = ['common', 'countries', 'profile']  # Focus on namespaces with differences
    
    language_data = defaultdict(lambda: defaultdict(dict))
    
    print("🎯 DETAILED DIFFERENCE ANALYSIS")
    print("=" * 60)
    
    # Load translation files for namespaces with differences
    for lang in languages:
        for namespace in namespaces:
            file_path = frontend_path / lang / f"{namespace}.json"
            if file_path.exists():
                keys = load_translation_file(file_path)
                language_data[lang][namespace] = keys
    
    # Analyze each namespace with differences
    for namespace in namespaces:
        print(f"\n📋 {namespace.upper()} NAMESPACE DIFFERENCES:")
        print("-" * 50)
        
        # Get all unique keys across all languages
        all_keys = set()
        for lang in languages:
            if namespace in language_data[lang]:
                all_keys.update(language_data[lang][namespace].keys())
        
        # Find keys that exist in some languages but not others
        key_presence = {}
        for key in all_keys:
            presence = []
            for lang in languages:
                if namespace in language_data[lang] and key in language_data[lang][namespace]:
                    presence.append(lang.upper())
            key_presence[key] = presence
        
        # Show keys that don't exist in all languages
        differences_found = False
        for key, langs in key_presence.items():
            if len(langs) != 3:  # Not present in all languages
                differences_found = True
                missing_langs = [l.upper() for l in languages if l.upper() not in langs]
                print(f"  🔍 Key: {key}")
                print(f"     ✅ Present in: {', '.join(langs)}")
                if missing_langs:
                    print(f"     ❌ Missing in: {', '.join(missing_langs)}")
                
                # Show the actual values
                for lang in langs:
                    lang_lower = lang.lower()
                    if namespace in language_data[lang_lower] and key in language_data[lang_lower][namespace]:
                        value = language_data[lang_lower][namespace][key]
                        # Truncate long values
                        if len(str(value)) > 60:
                            value = str(value)[:60] + "..."
                        print(f"     📝 {lang}: {value}")
                print()
        
        if not differences_found:
            print(f"  ✅ No differences found in {namespace} namespace")

    print("\n🔢 SUMMARY OF DIFFERENCES:")
    print("=" * 60)
    
    # Summary by namespace
    summary = {}
    for namespace in namespaces:
        all_keys = set()
        lang_counts = {}
        
        for lang in languages:
            if namespace in language_data[lang]:
                keys = set(language_data[lang][namespace].keys())
                all_keys.update(keys)
                lang_counts[lang] = len(keys)
        
        summary[namespace] = lang_counts
        print(f"📊 {namespace.upper()}:")
        for lang in languages:
            count = lang_counts.get(lang, 0)
            print(f"   {lang.upper()}: {count} keys")
        
        # Calculate differences
        max_keys = max(lang_counts.values()) if lang_counts else 0
        min_keys = min(lang_counts.values()) if lang_counts else 0
        if max_keys != min_keys:
            print(f"   📈 Difference: {max_keys - min_keys} keys")
        print()

if __name__ == "__main__":
    detailed_difference_analysis()