# %%
names: list = ["alice", "bob", "charlie"]

print(names[0])
print(names[-1])

names.append("Matheus")
print(names)

# %%
for name in names:
    print(f"{name.title()}, wellcome")
    
# %%
grade: list[float] = [9.88, 10, 8.70, 7.25]

max(grade)
min(grade)
avg = sum(grade) / len(grade)
print(avg)