"""Three SPARQL queries against the recipes ontology."""


def q1():
    """Q1 — List all recipes and their names.

    Variables in the SELECT: ?recipe ?name.
    Returns: 15 rows once the TTL has been extended to 15 recipes.
    """
    return """
PREFIX : <http://aispire.example.org/recipes/>

SELECT ?recipe ?name
WHERE {
    ?recipe a :Recipe ;
            :name ?name .
}
"""


def q2():
    return """
PREFIX :     <http://aispire.example.org/recipes/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT DISTINCT ?recipe ?name
WHERE {
    ?recipe a :Recipe ;
            :name    ?name ;
            :cuisine ?cuisine .
    { ?cuisine skos:prefLabel "Italian" }
    UNION
    { ?cuisine skos:altLabel  "italiano" }
}
"""


def q3():
    """Q3 — List recipes published after 2020 with their primary ingredient.

    Variables in the SELECT: ?recipe ?ingredient.
    """
    return """
PREFIX : <http://aispire.example.org/recipes/>

SELECT ?recipe ?ingredient
WHERE {
    ?recipe a :Recipe ;
            :year              ?year ;
            :primaryIngredient ?ingredient .
    FILTER (?year > 2020)
}
"""