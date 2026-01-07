# -*- coding: utf-8 -*-
{
    'name': "gestion_hospital",

    'summary': "Este módulo permite gestionar pacientes y médicos de un hospital",

    'description': """
       Los pacientes tienen los siguientes datos:
● Nombre y apellidos del paciente.
● Síntomas.

Para cada médico, tendremos un modelo con los siguientes datos:
● Nombre y apellidos del médico.
● Número de colegiado.

Por cada vez que un médico ha atendido a un paciente, tendremos un modelo indicando el diagnóstico.
Un paciente puede haber sido atendido por varios médicos y un médico puede haber atendido a varios pacientes.
    """,

    'author': "Daniel Rodríguez Tato",
    'website': "https://github.com/DanielRTato/SXE_Tarea18",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'demo/demo.xml'
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
