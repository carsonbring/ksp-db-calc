from ksp_db_calc.mission import Mission

m = Mission('Kerbin', 'Mun', 80_000, 20_000)
budget2 = m.delta_v_budget()
print('=== Kerbin -> Mun (no atmosphere, unchanged) ===')
for phase, dv in budget2.items():
    print(f'  {phase}: {dv:.1f} m/s')
print()

m2 = Mission('Mun', 'Kerbin', 20_000, 80_000)
budget = m2.delta_v_budget()
print('=== Mun -> Kerbin (with aerobraking) ===')
for phase, dv in budget.items():
    print(f'  {phase}: {dv:.1f} m/s')

print()



