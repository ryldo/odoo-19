
move = self.env['account.move'].browse(32)
print(f"DEBUG: Move {move.id} name: '{move.name}', l10n_latam_number: '{move.l10n_latam_document_number}'")
doc_type = move.l10n_latam_document_type_id
print(f"DEBUG: DocType: {doc_type.code} - {doc_type.name}, Prefix: '{doc_type.doc_code_prefix}'")

# Force writing document number
move.write({'l10n_latam_document_number': 'F001-00000012'})
self.env.cr.commit()

# Read back
move.invalidate_recordset()
print(f"DEBUG POST-WRITE: name: '{move.name}', l10n_latam_number: '{move.l10n_latam_document_number}'")

if not move.name or move.name == '/':
    print("CRITICAL: Name failed to persist even via shell!")
else:
    print("SUCCESS: Name persisted via shell.")
