LICENCIAS = {
    'reglas': [
        {
            'cabeza': ('debe_pagar', 'P', 'T', 'C'),
            'cuerpo': [('solicita_tramite', 'P', 'T'), ('costo_tramite', 'T', 'C')]
        },
        {
            'cabeza': ('solicita_tramite', 'P', 'T'),
            'cuerpo': [('es_ciudadano', 'P'), ('necesita_tramite', 'P', 'T')]
        }
    ],
    'hechos': [
        ('es_ciudadano', 'mario'),
        ('es_ciudadano', 'manuel'),
        ('es_ciudadano', 'pancracio'),
        ('es_ciudadano', 'daniela'),
        ('necesita_tramite', 'manuel', 'antecedentes'),
        ('necesita_tramite', 'pancracio', 'defuncion'),
        ('necesita_tramite', 'mario', 'matrimonio'),
        ('costo_tramite', 'antecedentes', 272.91),
        ('costo_tramite', 'defuncion', 244.00),
        ('costo_tramite', 'matrimonio', 476.00)
    ]
}
