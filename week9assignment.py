from dataclasses import dataclass, field
@dataclass
class Material:
    name : str
    kilograms : float
    cost_per_kg :float
    def total_cost(self) -> float:
        return self.kilograms * self.cost_per_kg
@dataclass
class Project:
    title : str
    units : int
    materials : list[Material] = field(default_factory=list)
    total_cost : float = field(init=False)

    def __post_init__(self):
        self._update()
    def _update(self):
        total = 0
        for m in self.materials:
            total += m.total_cost()
        self.total_cost = total
    def add_material(self, material: Material):
        self.materials.append(material)
        self._update()
    def cost_per_unit(self) -> float:
        return self.total_cost / self.units
    def scale(self, new_units: int):
        if self.units == 0:
            self.units = new_units
        else:
            factor = new_units / self.units

            for material in self.materials:
                material.kilograms *= factor
            self.units = new_units
        self._update()
    def display(self) -> str:
        summary = f'{self.title} {self.units} units'
        for m in self.materials:
            summary += f"{m.name}: {m.kilograms}kg (${m.total_cost():.1f})\n"
        summary += f"Per unit: ${self.cost_per_unit():.2f}"
        return summary
    
p = Project("Bookshelf", 10)
p.add_material(Material("Wood", 50.0, 8.0))
p.add_material(Material("Nails", 5.0, 3.5))
p.add_material(Material("Varnish", 10.0, 12.0))

print(p.total_cost)
print(p.cost_per_unit())
print(p.display())

p.scale(5)
print(p.display())

        