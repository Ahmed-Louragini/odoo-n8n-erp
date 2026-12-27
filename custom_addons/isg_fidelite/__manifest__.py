{
    'name': 'ISG Fidélité Client',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': 'Points et niveaux de fidélité sur les commandes confirmées',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/fidelite_views.xml',
    ],
    'application': True,
    'license': 'LGPL-3',
}
