class Solution:

    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)

        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        missing = 3 - (has_lower + has_upper + has_digit)

        
        runs = []
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            run_len = j - i
            if run_len >= 3:
                runs.append(run_len)
            i = j

        if n < 6:
            
            return max(missing, 6 - n)

        replacements = sum(r // 3 for r in runs)

        if n <= 20:
            return max(missing, replacements)

        
        deletions = n - 20
        rem_deletions = deletions

       
        for idx, r in enumerate(runs):
            if rem_deletions > 0 and r % 3 == 0:
                runs[idx] -= 1
                rem_deletions -= 1

        for idx, r in enumerate(runs):
            if rem_deletions >= 2 and r % 3 == 1:
                runs[idx] -= 2
                rem_deletions -= 2

        if rem_deletions > 0:
            total_saved = sum(max(0, r // 3) for r in runs)
            extra_saved = min(total_saved, rem_deletions // 3)
            replacements = sum(r // 3 for r in runs) - extra_saved
        else:
            replacements = sum(r // 3 for r in runs)

        return deletions + max(missing, replacements)