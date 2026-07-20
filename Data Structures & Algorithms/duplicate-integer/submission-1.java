class Solution {
    public boolean hasDuplicate(int[] nums) {
        Set<Integer> uniqueElements = new HashSet<>();
            for (int element : nums) {
                if (!uniqueElements.add(element)) { 
                    return true; 
                }
            }
            return false;
    }
}