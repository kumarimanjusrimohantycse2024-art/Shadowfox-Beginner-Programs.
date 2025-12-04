def format_number(number, format_specifier):
    """Formats a number using the specified format specifier."""
    # The format() method is used inside the function to apply the specifier.
    # The 'f-string' or 'str.format()' method handles the conversion based on the specifier.
    return "Formatted result: '{:{}}'".format(number, format_specifier)

# Arguments: 145 and 'o' (octal representation)
result_1 = format_number(145, 'o')
print(result_1)
