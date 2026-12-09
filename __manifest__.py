{
    'name': 'Inventory Location Analytic Account',
    'version': '19.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Link Analytic Accounts to Inventory Locations and trace them across stock moves and accounting entries',
    'author': 'Top Technologies',
    'license': 'LGPL-3',
    'depends': [
        'stock',
        'analytic',
        'stock_account',
    ],
    'data': [
        'views/stock_location_views.xml',
        'views/stock_picking_views.xml',
        'views/stock_move_line_views.xml',
    ],
    'installable': True,
    'application': False,
}
