def max_avg_subarray(nums, k):
  if len(nums) >= k:
    somme = sum(nums[:k])
    max_avg = somme/k
    for i in range(k, len(nums)):
      somme += nums[i] - nums[i - k]
      max_a = somme/k
      if max_a > max_avg:
        max_avg = max_a
    return max_avg 
    
    
