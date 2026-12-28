class Solution {
    public boolean isPowerOfThree(int num) {
        while (num > 2) {
            if (num % 3 != 0) {
                return false;
            }
            num /= 3;
        }
        return num == 1;
    }
}