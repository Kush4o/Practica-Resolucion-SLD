import sys
import base_conocimiento

KB_LICENCIAS = base_conocimiento.LICENCIAS

def es_variable(termino):
    return isinstance(termino, str) and (termino[0].isupper() or termino[0] == '_')

def aplicar_sustituciones(termino, sustituciones):
    if es_variable(termino):
        while termino in sustituciones:
            termino_nuevo = sustituciones[termino]
            if termino_nuevo == termino:
                break
            termino = termino_nuevo
        return termino
    elif isinstance(termino, tuple):
        return tuple(aplicar_sustituciones(t, sustituciones) for t in termino)
    else:
        return termino

def unificacion(p1, p2, sustituciones):
    subs = sustituciones.copy()
    p1 = aplicar_sustituciones(p1, subs)
    p2 = aplicar_sustituciones(p2, subs)
    if p1 == p2:
        return subs
    elif es_variable(p1):
        subs[p1] = p2
        return subs
    elif es_variable(p2):
        subs[p2] = p1
        return subs
    elif isinstance(p1, tuple) and isinstance(p2, tuple):
        if len(p1) != len(p2):
            return None
        for i in range(len(p1)):
            subs_nuevas = unificacion(p1[i], p2[i], subs)
            if subs_nuevas is None:
                return None
            subs = subs_nuevas
        return subs
    else:
        return None
    
def solve(kb, lista_queries, sustituciones, ruta_derivacion):
    if not lista_queries:
        yield sustituciones, ruta_derivacion
        return
    query_actual = lista_queries[0]
    queries_restantes = lista_queries[1:]
    query_sustituida = aplicar_sustituciones(query_actual, sustituciones)

    for hechos in kb['hechos']:
        subs_unificacion = unificacion(query_sustituida, hechos, sustituciones)
        
        if subs_unificacion is not None:
            ruta = ruta_derivacion + [f"Query: {query_sustituida} -> Unifica con HECHO: {hechos}"]
            yield from solve(kb, queries_restantes, subs_unificacion, ruta)

    for regla in kb['reglas']:
        cabeza = regla['cabeza']
        cuerpo = regla['cuerpo']
        subs_unificacion = unificacion(query_sustituida, cabeza, sustituciones)
        
        if subs_unificacion is not None:
            nuevas_queries = cuerpo + queries_restantes 
            
            ruta = ruta_derivacion + [f"Query: {query_sustituida} -> Unifica con REGLA: {cabeza} :- {cuerpo}"]
            yield from solve(kb, nuevas_queries, subs_unificacion, ruta)
def sld_solve(kb, query):

    print(f"Inicio de la consulta: {query}\n")
    global VAR_COUNTER
    VAR_COUNTER = 0

    query_inicial = [query] 
    soluciones_encontradas = 0

    for i, (solucion, ruta) in enumerate(solve(KB_LICENCIAS, query_inicial, {}, [])):
        soluciones_encontradas += 1
        print(f"Solución {soluciones_encontradas}")
        
        variables_query = [t for t in query if es_variable(t) and t[0].isupper()]
        if not variables_query:
            print("Resultado: Verdadero (True)")
        else:
            print("Sustituciones:")
            for var in variables_query:
                valor_final = aplicar_sustituciones(var, solucion)
                print(f"  {var} = {valor_final}")

        print("\nRuta de derivación (paso a paso):")
        for j, paso in enumerate(ruta):
            print(f"  {j+1}. {paso}")
        print("-" * (17 + len(str(soluciones_encontradas))))
    
    if soluciones_encontradas == 0:
        print("Resultado: Falso (False)")
        print("No se encontraron soluciones.")

if __name__ == "__main__":
    print("   Demostración de Resolución SLD    ")

    # Query 1: ¿Quién necesita defuncion?
    query1 = ('solicita_tramite', 'pancracio', 'defuncion')
    sld_solve(KB_LICENCIAS, query1)

    # Query 2: ¿Cuánto debe pagar manuel por antecedentes?
    query2 = ('debe_pagar', 'manuel', 'antecedentes', 'Costo')
    sld_solve(KB_LICENCIAS, query2)
    
    # Query 3: ¿santiago es ciudadano? (Falso)
    query3 = ('es_ciudadano', 'santiago')
    sld_solve(KB_LICENCIAS, query3)