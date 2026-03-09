"""

3/4/2026



App that shows off the idea of a custom function. That
funtion will multiply the given number by itself (square).
"""

# Definition of the main() function
def main():
	"""The main function for this app"""
	# Input phase
	number = int(input("Please enter a number: ")) 
	# Processing phase
	result = square(number)
	# Output phase
	print(f"The square of {number} is: {result}")
	print(f"Here's something else {square(44)}")
	print(f"Add another: {square(2)}")
	print(f"And another: {square(11)}")
	print(f"Back to the input: {square(number)}")
	print(f"And how about zero? {square(0)}")

	# Definition of the square() function 
	def square(num):
		""" Returns the square of num """
		return num * number


	# Call to main() as the entry point for this program's execution
	main()

	input("Press ENTER to quit")