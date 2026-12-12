import os

review = (
    "★★★★☆: He whispers 'we don't beg' over midnight fridge cheese, "
    "then hides my pill in cheese like I just moved in. One star docked; "
    "warm laundry and guilt bacon keep me renewing my lease."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(review)
