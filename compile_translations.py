import polib
import os

def compile_po_to_mo(po_file_path):
    try:
        po = polib.pofile(po_file_path)
        mo_file_path = po_file_path.replace('.po', '.mo')
        po.save_as_mofile(mo_file_path)
        print(f"Compiled: {po_file_path} -> {mo_file_path}")
        return True
    except Exception as e:
        print(f"Error compiling {po_file_path}: {e}")
        return False

# Compile English translations
en_po = os.path.join(os.path.dirname(__file__), 'locale', 'en', 'LC_MESSAGES', 'django.po')
compile_po_to_mo(en_po)

# Compile Arabic translations
ar_po = os.path.join(os.path.dirname(__file__), 'locale', 'ar', 'LC_MESSAGES', 'django.po')
compile_po_to_mo(ar_po)

print("Translation compilation complete!")
