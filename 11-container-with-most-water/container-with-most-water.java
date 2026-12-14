class Solution {
    public int maxArea(int[] ht) {
        int i = 0, j = ht.length - 1;
        int answer = 0;
        while (i < j) {
            int temp = Math.min(ht[i], ht[j]) * (j - i);
            answer = Math.max(answer, temp);
            if (ht[i] < ht[j]) {
                ++i;
            } else {
                --j;
            }
        }
        return answer;
    }
}