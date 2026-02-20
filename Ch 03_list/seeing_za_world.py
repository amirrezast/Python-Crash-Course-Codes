countries = ['japan', 'italy', 'america', 'france', 'england']
print(f'\n\tORIGINAL countries: {countries}')

sorted_countries = sorted(countries)
print(f'\nsorted countries: {sorted_countries}')
print(f'ORIGINAL countries: {countries}')

reverse_sorted_countries = sorted(countries, reverse=True)
print(f'\nReverse sorted countries countries: {reverse_sorted_countries}')
print(f'ORIGINAL countries: {countries}')

print(f'\nORIGINAL countries: {countries}')
countries.reverse()
print(f'ORIGINAL countries get reversed: {countries}')
countries.reverse()
print(f'ORIGINAL countries back to normal: {countries}')

print(f'\nORIGINAL countries: {countries}')
countries.sort()
print(f'ORIGINAL countries get sorted: {countries}')
countries.sort(reverse=True)
print(f'ORIGINAL countries get sorted & reversed: {countries}')

print(f'\nI want to see {len(countries)} countries including:')
for country in sorted_countries:
    print(f'\t\t\t\t\t\t\t\t\t"{country.title()}"')
