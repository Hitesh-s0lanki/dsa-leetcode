package java.twopointer;

public class TrappingRainWater {

    class Solution {
        public int trap(int[] height) {
            int n = height.length;
            int total = 0;

            int lMax = 0, rMax = 0, l = 0, r = n - 1;

            while (l < r) {
                if (height[l] <= height[r]) {
                    if (lMax > height[l])
                        total += lMax - height[l];
                    else
                        lMax = height[l];
                    l++;
                } else {
                    if (rMax > height[r])
                        total += rMax - height[r];
                    else
                        rMax = height[r];
                    r--;
                }
            }

            return total;
        }
    }

    public static void main(String[] args) {

    }
}
