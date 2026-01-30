# Odoo .po File Translator - UPDATED VERSION

This Python script automatically translates Odoo .po translation files using Google Translate.

## 🔧 Installation

### Method 1: Using deep-translator (RECOMMENDED)
```bash
pip install deep-translator --break-system-packages
```

### Method 2: Using googletrans (Alternative)
```bash
pip install googletrans==4.0.0-rc1 --break-system-packages
```

**Note:** `deep-translator` is more reliable and handles Arabic better!

## 🚀 Usage

### Quick Start
```bash
# Use the improved version (recommended)
python translate_po_improved.py your_file.po

# Or the original version
python translate_po.py your_file.po
```

### Command Line Options
```bash
python translate_po_improved.py <input.po> [target_lang] [source_lang] [output.po]
```

### Examples

**Translate to Arabic (default):**
```bash
python translate_po_improved.py my_odoo_module.po
# or specify explicitly
python translate_po_improved.py my_odoo_module.po ar
```

**Translate to Spanish:**
```bash
python translate_po_improved.py my_odoo_module.po es
```

**Translate from French to German:**
```bash
python translate_po_improved.py my_odoo_module.po de fr
```

**Custom output file:**
```bash
python translate_po_improved.py my_odoo_module.po ar en arabic_translation.po
```

## 📋 Language Codes

| Language | Code |
|----------|------|
| Arabic | `ar` |
| Spanish | `es` |
| French | `fr` |
| German | `de` |
| Italian | `it` |
| Portuguese | `pt` |
| Russian | `ru` |
| Chinese (Simplified) | `zh-CN` |
| Japanese | `ja` |
| Korean | `ko` |
| English | `en` |
| Dutch | `nl` |
| Turkish | `tr` |
| Hindi | `hi` |

## 🐛 Troubleshooting - If Arabic Translation Doesn't Work

### Problem 1: No translation library installed
**Error:** `No translation library available`

**Solution:**
```bash
pip install deep-translator --break-system-packages
```

### Problem 2: Import errors
**Error:** `ImportError: No module named 'deep_translator'`

**Solution:**
```bash
# Make sure you're using the right pip
python3 -m pip install deep-translator --break-system-packages

# Or try with sudo if needed
sudo pip install deep-translator
```

### Problem 3: Connection/network errors
**Error:** `Translation error` or timeout messages

**Solution:**
- Check your internet connection
- Try again after a few minutes (Google may rate limit)
- Use smaller .po files (split large files)

### Problem 4: Arabic text shows as question marks or boxes
**Cause:** File encoding issue

**Solution:**
- Make sure your .po file is UTF-8 encoded
- Check the output file has this header:
```
"Content-Type: text/plain; charset=UTF-8\n"
```

### Problem 5: Some strings not translated
**Causes:**
- Strings already have translations (script skips these)
- Empty msgid entries
- Very long text (>5000 characters)

**Solution:**
- Check the console output - it shows which entries were skipped
- For already translated entries, the script won't overwrite them
- Split very long strings into smaller parts

### Problem 6: Script runs but no Arabic appears
**Check these:**

1. **Verify the output file:**
```bash
# Open the translated file and search for Arabic
cat your_file_translated.po | grep -A 1 'msgstr'
```

2. **Test with a simple file:**
Create a test file `test.po`:
```
msgid "Hello"
msgstr ""

msgid "Welcome"
msgstr ""
```

Then run:
```bash
python translate_po_improved.py test.po ar
cat test_translated.po
```

You should see Arabic text in the output!

3. **Check the script output:**
The script prints each translation as it happens. Look for lines like:
```
[1/5] Translating: Hello...
          → مرحبا
```

## 📝 What the Script Does

1. ✅ Reads your .po file
2. ✅ Finds all entries where `msgstr ""` is empty
3. ✅ Translates the `msgid` text to your target language
4. ✅ Creates a new file with translations filled in
5. ✅ Shows progress and results in the terminal
6. ✅ Original file remains unchanged

## 📊 Example Output

**Before (input.po):**
```po
msgid "Save"
msgstr ""

msgid "Cancel"  
msgstr ""

msgid "Welcome to Odoo"
msgstr ""
```

**After (input_translated.po):**
```po
msgid "Save"
msgstr "حفظ"

msgid "Cancel"
msgstr "إلغاء"

msgid "Welcome to Odoo"
msgstr "مرحبا بكم في Odoo"
```

## ⚡ Tips for Best Results

1. **Use the improved version** (`translate_po_improved.py`) - it has better error handling
2. **Install deep-translator** - more reliable than googletrans
3. **Check your internet** - translation requires an active connection
4. **Be patient** - large files take time (the script adds small delays to avoid rate limits)
5. **Check the output** - the script shows each translation in real-time
6. **Keep originals** - the script never modifies your original file

## 🆘 Still Having Issues?

If Arabic translation still doesn't work:

1. **Run in verbose mode:**
```bash
python translate_po_improved.py your_file.po ar 2>&1 | tee translation.log
```

2. **Check what library is being used:**
The script prints "Using deep-translator library" or "Using googletrans library" at startup

3. **Test the translation library directly:**
```python
from deep_translator import GoogleTranslator
translator = GoogleTranslator(source='en', target='ar')
result = translator.translate('Hello')
print(result)  # Should print: مرحبا
```

4. **Try a different translation library:**
If one doesn't work, try the other option from the installation section

## 📦 Files Included

- `translate_po_improved.py` - Main script (RECOMMENDED - use this one!)
- `translate_po.py` - Original version
- `requirements.txt` - Dependencies
- `README.md` - This file

## 🎯 Quick Command Reference

```bash
# Install library
pip install deep-translator --break-system-packages

# Basic usage (translate to Arabic)
python translate_po_improved.py myfile.po

# Translate to Spanish
python translate_po_improved.py myfile.po es

# Full command with all options
python translate_po_improved.py input.po ar en output.po
```

---

**Note:** This tool uses Google Translate API which requires internet connection and may have rate limits for heavy usage.
