from rdflib import Graph
from queries import q1, q2, q3

g = Graph()
g.parse("recipes_partial.ttl", format="turtle")

print("=" * 40)
print("Q1 — All Recipes:")
for row in g.query(q1()):
    print(f"  {row.name}")

print("=" * 40)
print("Q2 — Italian Recipes:")
for row in g.query(q2()):
    print(f"  {row.name}")

print("=" * 40)
print("Q3 — Post-2020 Recipes + Ingredient:")
for row in g.query(q3()):
    print(f"  {row.recipe.split('/')[-1]} → {row.ingredient.split('/')[-1]}")