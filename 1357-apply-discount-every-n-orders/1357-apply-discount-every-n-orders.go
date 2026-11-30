type Cashier struct {
    n int
	discount int
	products []int
	prices []int
	product_map map[int]int
	count int
}


func Constructor(n int, discount int, products []int, prices []int) Cashier {
	PriceMap:=make(map[int]int,len(products))
	val := min(len(products), len(prices))
    for i := range val {
    	PriceMap[products[i]] = prices[i]
    }
    cashiar:=Cashier{n:n,discount:discount,products:products,prices:prices,product_map: PriceMap,count:0}
	
	return  cashiar
}


func (this *Cashier) GetBill(product []int, amount []int) float64 {
	total := 0

	for i := 0; i < len(product); i++ {
		total += this.product_map[product[i]] * amount[i]
	}

	this.count++
	ans := float64(total)
	if this.count%this.n == 0 {
		ans = ans * (float64(100-this.discount) / 100.0)
	}
	return ans
}
