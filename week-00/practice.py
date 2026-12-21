# Varible definded 
name: str ="Darshit Shah"
years: int =5
is_active: bool =False

# Indentation is the block

def monthly_income(hourly_rate: float, hours: int =160) -> float:
    return hourly_rate * hours
print(monthly_income(50,hours=120))

def is_senior(years: int) -> bool:
   return years>=5
     

def total_hours(days: list[int]) -> int:
    total=0;
    for day in days:
        total=total+day
    return total


def skill_report(skills: dict[str, int]) -> None:
    for lang, Skill_exp in skills.items():
        print(f"{lang}: {Skill_exp} years.")

# List = List<T>
skills: list[str] =[".Net","SQL", "Payments"]
skills.append("Paython")
print(skills[0], skills[-1],skills[1:3])


# Dict = Dictionary<K,V>
rates: dict[str, float] = {"Csharp": 60.0, "paython":0.0}
rates["paython"] =70.0


for lang, rate in rates.items():
    print(f"{lang}: {rate}")

if is_senior(years) and is_active:
    print(f"{name} is Senior." )
else:
    print(f"{name} is Junior.")

print(monthly_income(50))
print(is_senior(8))
print(total_hours([8, 7, 9, 6, 8]))
skill_report({".NET": 8, "SQL": 8, "Python": 0})
