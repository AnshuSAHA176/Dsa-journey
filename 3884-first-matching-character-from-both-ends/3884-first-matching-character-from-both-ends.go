
import (

	"math"
)

func firstMatchingIndex(s string) int {
     
    min_index := math.MaxInt
    for i:=0;i<len(s);i++{
        if s[i]==s[len(s)-i-1]{
            min_index=min(min_index,i)
        }
    }
    if min_index == math.MaxInt {
	min_index = -1
    }
    return min_index
}