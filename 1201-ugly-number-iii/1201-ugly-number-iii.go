func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func lcm(a, b int) int {
	return a / gcd(a, b) * b
}

func nthUglyNumber(n int, a int, b int, c int) int {
	ab := lcm(a, b)
	bc := lcm(b, c)
	ac := lcm(a, c)
	abc := lcm(ab, c)

	left, right := 1, 2_000_000_000
	for left < right {
		mid := left + (right-left)/2
		counter := mid/a + mid/b + mid/c - mid/ab - mid/bc - mid/ac + mid/abc

		if counter < n {
			left = mid + 1
		} else {
			right = mid
		}
	}
	return left
}