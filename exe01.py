# %%
names: list = ["alice", "bob", "charlie"]

print(names[0])
print(names[-1])

names.append("Matheus")
print(names)

# %%
for name in names:
    print(f"{name.title()}, wellcome")
    
