{
    'name': 'Gestión de Combustible Avanzada',
    'version': '2.0',
    'name_tech': 'combustible1',
    'summary': 'Control de Horómetros, Kilometrajes y Abastecimiento de Combustible',
    'description': """
        Módulo avanzado para el control de combustible:
        - Soporte para Maquinaria (Horas) y Vehículos (KM).
        - Gestión PROPIA de Vehículos.
        - Cálculo de Consumo Real vs Teórico.
        - Registro de Abastecimiento.
    """,
    'category': 'Operations/Fleet',
    'author': 'Antigravity',
    'depends': ['hr', 'stock', 'purchase', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/access_bootstrap.xml',
        'data/extra_sequence.xml',
        'views/fuel_log_views.xml',
        'views/vehicle_views.xml',
        'views/fuel_extra_views.xml',
        'views/product_brand_views.xml',
        'views/performance_stats_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
