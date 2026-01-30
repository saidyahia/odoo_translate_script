#!/usr/bin/env python3
"""
Odoo .po File Translator - Improved Version
Supports multiple translation backends with better error handling
"""

import re
import os
import time
from pathlib import Path

# Try to import translation libraries
TRANSLATOR_TYPE = None

try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_TYPE = 'deep_translator'
    print("Using deep-translator library")
except ImportError:
    try:
        from googletrans import Translator as GoogleTrans
        TRANSLATOR_TYPE = 'googletrans'
        print("Using googletrans library")
    except ImportError:
        print("WARNING: No translation library found!")
        print("Please install one of the following:")
        print("  pip install deep-translator --break-system-packages")
        print("  OR")
        print("  pip install googletrans==4.0.0-rc1 --break-system-packages")
        TRANSLATOR_TYPE = None


class PoFileTranslator:
    def __init__(self, source_lang='en', target_lang='ar'):
        """
        Initialize the translator
        
        Args:
            source_lang: Source language code (default: 'en' for English)
            target_lang: Target language code (default: 'ar' for Arabic)
        """
        self.source_lang = source_lang
        self.target_lang = target_lang
        self.translator = None
        self.translation_count = 0
        
        if TRANSLATOR_TYPE == 'deep_translator':
            self.translator = GoogleTranslator(source=source_lang, target=target_lang)
        elif TRANSLATOR_TYPE == 'googletrans':
            self.translator = GoogleTrans()
        else:
            raise ImportError("No translation library available. Please install deep-translator or googletrans.")
        
    def parse_po_file(self, file_path):
        """Parse a .po file and return its content"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    
    def find_all_entries(self, content):
        """Find all msgid/msgstr pairs in the content"""
        # Pattern to match msgid and msgstr pairs
        pattern = r'(msgid\s+"([^"]*)"\nmsgstr\s+"([^"]*)")'
        matches = re.finditer(pattern, content)
        
        entries = []
        for match in matches:
            full_match = match.group(1)
            msgid = match.group(2)
            msgstr = match.group(3)
            start_pos = match.start()
            end_pos = match.end()
            
            entries.append({
                'full': full_match,
                'msgid': msgid,
                'msgstr': msgstr,
                'start': start_pos,
                'end': end_pos
            })
        
        return entries
    
    def translate_text(self, text):
        """Translate text using the available translator"""
        if not text or text.strip() == '':
            return text
        
        try:
            if TRANSLATOR_TYPE == 'deep_translator':
                # deep-translator
                translated = self.translator.translate(text)
                return translated
            elif TRANSLATOR_TYPE == 'googletrans':
                # googletrans
                translated = self.translator.translate(
                    text, 
                    src=self.source_lang, 
                    dest=self.target_lang
                )
                return translated.text
            else:
                return text
                
        except Exception as e:
            print(f"Translation error for '{text[:50]}...': {e}")
            return text
    
    def translate_po_file(self, input_file, output_file=None):
        """
        Translate an entire .po file
        
        Args:
            input_file: Path to input .po file
            output_file: Path to output .po file (optional)
        """
        if output_file is None:
            # Create output filename
            input_path = Path(input_file)
            output_file = input_path.parent / f"{input_path.stem}_translated{input_path.suffix}"
        
        print(f"\n{'='*60}")
        print(f"Reading: {input_file}")
        print(f"{'='*60}")
        
        content = self.parse_po_file(input_file)
        entries = self.find_all_entries(content)
        
        print(f"Found {len(entries)} translation entries")
        print(f"Translating from '{self.source_lang}' to '{self.target_lang}'...")
        print(f"{'='*60}\n")
        
        # Track replacements
        replacements = []
        
        for i, entry in enumerate(entries):
            msgid = entry['msgid']
            msgstr = entry['msgstr']
            
            # Only translate if msgstr is empty and msgid is not
            if msgid and not msgstr:
                print(f"[{i+1}/{len(entries)}] Translating: {msgid[:60]}...")
                
                translated = self.translate_text(msgid)
                
                if translated and translated != msgid:
                    print(f"           → {translated[:60]}")
                    self.translation_count += 1
                    
                    # Store the replacement
                    old_text = f'msgid "{msgid}"\nmsgstr ""'
                    new_text = f'msgid "{msgid}"\nmsgstr "{translated}"'
                    replacements.append((old_text, new_text))
                else:
                    print(f"           → (translation failed or unchanged)")
                
                # Small delay to avoid rate limiting
                time.sleep(0.1)
            elif msgstr:
                print(f"[{i+1}/{len(entries)}] Skipping (already translated): {msgid[:60]}")
        
        # Apply all replacements
        new_content = content
        for old_text, new_text in replacements:
            new_content = new_content.replace(old_text, new_text, 1)
        
        # Write translated content
        print(f"\n{'='*60}")
        print(f"Writing to: {output_file}")
        print(f"Translated: {self.translation_count} entries")
        print(f"{'='*60}\n")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"✓ Translation complete!")
        print(f"✓ Output saved to: {output_file}")
        print(f"✓ Total translations: {self.translation_count}")
        
        return output_file


def main():
    """Main function with CLI interface"""
    import sys
    
    print("\n" + "="*60)
    print("Odoo .po File Translator")
    print("="*60 + "\n")
    
    if TRANSLATOR_TYPE is None:
        print("ERROR: No translation library available!")
        print("\nPlease install one of these:")
        print("  pip install deep-translator --break-system-packages")
        print("  pip install googletrans==4.0.0-rc1 --break-system-packages")
        return
    
    # Get input file
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = input("Enter the path to your .po file: ").strip()
    
    if not os.path.exists(input_file):
        print(f"ERROR: File '{input_file}' not found!")
        return
    
    # Get target language
    if len(sys.argv) > 2:
        target_lang = sys.argv[2]
    else:
        print("\nCommon language codes:")
        print("  ar=Arabic, es=Spanish, fr=French, de=German, it=Italian")
        print("  pt=Portuguese, ru=Russian, zh-CN=Chinese, ja=Japanese")
        target_lang = input("\nEnter target language code [default: ar]: ").strip()
        if not target_lang:
            target_lang = 'ar'
    
    # Get source language
    if len(sys.argv) > 3:
        source_lang = sys.argv[3]
    else:
        source_lang = input("Enter source language code [default: en]: ").strip()
        if not source_lang:
            source_lang = 'en'
    
    # Get output file (optional)
    output_file = None
    if len(sys.argv) > 4:
        output_file = sys.argv[4]
    
    # Create translator and translate
    try:
        translator = PoFileTranslator(source_lang=source_lang, target_lang=target_lang)
        translator.translate_po_file(input_file, output_file)
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
