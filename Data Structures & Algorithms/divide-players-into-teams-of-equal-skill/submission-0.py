class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        skill.sort()
        l, r = 0, len(skill) - 1
        total_chem = 0
        skill_sum = skill[0] + skill[-1]
        
        while l < r:
            curr_sum = skill[l] + skill[r]
            if curr_sum != skill_sum:
                return -1
            total_chem += skill[l] * skill[r]
            l += 1
            r -= 1
        
        return total_chem
