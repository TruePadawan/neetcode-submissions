class StockSpanner {
    public ArrayDeque<int[]> stack;
    public StockSpanner() {
        stack = new ArrayDeque<>();
    }
    
    public int next(int price) {
        int span = 1;
        while(stack.size() > 0 && stack.peek()[0] <= price) {
            int[] past = stack.pop();
            span += past[1];
        }
        stack.push(new int[] {price, span});
        return span;
    }
}

/**
 * Your StockSpanner object will be instantiated and called as such:
 * StockSpanner obj = new StockSpanner();
 * int param_1 = obj.next(price);
 */