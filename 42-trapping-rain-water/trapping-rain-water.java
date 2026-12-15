class Solution {
    public int trap(int[] height) {
        int num = height.length;
        int[] left = new int[num];
        int[] right = new int[num];
        left[0] = height[0];
        right[num - 1] = height[num - 1];
        for (int i = 1; i < num; ++i) {
            left[i] = Math.max(left[i - 1], height[i]);
            right[num - i - 1] = Math.max(right[num - i], height[num - i - 1]);
        }
        int answer = 0;
        for (int i = 0; i < num; ++i) {
            answer += Math.min(left[i], right[i]) - height[i];
        }
        return answer;
    }
}