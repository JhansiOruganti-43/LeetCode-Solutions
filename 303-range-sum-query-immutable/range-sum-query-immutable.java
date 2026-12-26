class NumArray {
    private int[] sos;

    public NumArray(int[] nums) {
        int num = nums.length;
        sos = new int[num + 1];
        for (int i = 0; i < num; ++i) {
            sos[i + 1] = sos[i] + nums[i];
        }
    }

    public int sumRange(int left, int right) {
        return sos[right + 1] - sos[left];
    }
}

/**
 * Your NumArray object will be instantiated and called as such:
 * NumArray obj = new NumArray(nums);
 * int param_1 = obj.sumRange(left,right);
 */