from odoo import api, SUPERUSER_ID

def post_init_hook(env):
    """Lógica para asegurar que los impuestos de compras estén configurados para Perú"""
    pe_companies = env['res.company'].search([]).filtered(lambda c: c.country_id.code == 'PE')
    for company in pe_companies:
        # Buscar el impuesto IGV 18% para Compras
        igv_purchase = env['account.tax'].search([
            ('company_id', '=', company.id),
            ('type_tax_use', '=', 'purchase'),
            ('amount', '=', 18.0),
            ('active', '=', True)
        ], limit=1)
        
        if not igv_purchase:
            # Si no existe, intentar crearlo basandose en el template (o manualmente)
            print(f"Empresa {company.name}: No se encontró IGV 18% para compras. Creando...")
            env['account.tax'].create({
                'name': 'IGV 18% (Compras)',
                'description': 'IGV 18%',
                'amount': 18.0,
                'type_tax_use': 'purchase',
                'company_id': company.id,
                'l10n_pe_edi_tax_code': '1000',
            })
        else:
            print(f"Empresa {company.name}: IGV 18% para compras ya configurado.")
            
        # Establecer como impuesto por defecto en productos si es necesario
        company.account_purchase_tax_id = igv_purchase
