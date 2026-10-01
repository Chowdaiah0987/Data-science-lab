import matplotlib.pyplot as plt
months = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = [140, 170, 200, 190, 240, 280]
expenses = [90, 110, 130, 120, 150, 180]
fig, ax = plt.subplots(2, 1, figsize=(10, 8))
# Sales
ax[0].plot(months, sales, marker="o", linewidth=2, label="Sales")
ax[0].set_title("Monthly Sales")
ax[0].set_xlabel("Month")
ax[0].set_ylabel("Sales")
ax[0].annotate(
    "Highest Sales",
    xy=("Dec", 280),
    xytext=("Oct", 300),
    arrowprops=dict(arrowstyle="->")
)
ax[0].legend()
ax[0].grid(True)

# Expenses
ax[1].plot(months, expenses, marker="s", linewidth=2, label="Expenses")
ax[1].set_title("Monthly Expenses")
ax[1].set_xlabel("Month")
ax[1].set_ylabel("Expenses")
ax[1].annotate(
    "Highest Expense",
    xy=("Dec", 180),
    xytext=("Oct", 200),
    arrowprops=dict(arrowstyle="->")
)
ax[1].legend()
ax[1].grid(True)
fig.suptitle("Monthly Sales and Expenses Analysis", fontsize=16)
plt.tight_layout()
plt.savefig("monthly_sales_expenses.png", dpi=300, bbox_inches="tight")
plt.show()