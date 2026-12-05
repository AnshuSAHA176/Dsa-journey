func resultingString(s string) string {
    stack:=make([]rune,0,len(s))
    for _,char := range s{
        if len(stack) > 0 {
    	top := stack[len(stack)-1]
    	diff := int(top) - int(char)
    
    	if diff == 1 || diff == -1 || (top == 'a' && char == 'z') || (top == 'z' && char == 'a') {
        stack=stack[:len(stack)-1]
		continue
    }
	
}
stack = append(stack, char)
    }
	return  string(stack)
}