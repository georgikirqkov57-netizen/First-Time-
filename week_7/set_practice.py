
# Week 7 - Practising sets with tuples

# Create a set containing tuples
web_browser_usage = {
    ("Chrome", 10),
    ("Firefox", 9),
    ("Edge", 3)
}

# Add a new browser
web_browser_usage.add(("Opera", 1))

# Try to add an existing browser again
web_browser_usage.add(("Chrome", 10))

# Remove Edge
web_browser_usage.remove(("Edge", 3))

# Display the result
print(web_browser_usage)
