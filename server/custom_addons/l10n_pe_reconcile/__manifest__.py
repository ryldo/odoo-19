{
    "name": "Conciliación Bancaria Personalizada (Perú)",
    "version": "19.0.1.0.0",
    "author": "Antigravity / OPeru",
    "category": "Accounting/Localizations",
    "summary": "Método de conciliación bancaria adaptado a necesidades contables de Perú y SUNAT Formato 1.2",
    "depends": [
        "account",
        "mail",
        "l10n_pe_edi_catalog",
        "l10n_pe_ple_reports",
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/ir_sequence_data.xml",
        "wizard/reconcile_import_wizard_views.xml",
        "views/reconcile_worktable_views.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
