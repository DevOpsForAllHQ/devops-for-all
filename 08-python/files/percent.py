def percent(used, total):
    if total <= 0:
        raise ValueError("total must be positive")
    return used / total * 100


try:
    value = percent(50, 0)
except ValueError as e:
    print(f"Cannot compute: {e}")
else:
    print(f"Used: {value:.0f}%")
finally:
    print("Check finished")
