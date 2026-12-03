class Solution:
    def reorganizeString(self, s: str) -> str:
        

        # intuiition: use a frequency map and store it in a max heap. want to pop most frequent value first and store it in temp variable that saves letter and its updated frequency. pop and append the next variable then push previous letter and replace it with the newly popped variable.
        # catch impossible cases first, where if a letter shows up more than half of the number of length



        freq_map = {}
        max_heap = []
        result = ""
        for c in s:
            freq_map[c] = 1 + freq_map.get(c,0)
            if freq_map[c] > (len(s)+1)//2:
                return ""

        for key, value in freq_map.items():
            heapq.heappush(max_heap, (-value, key))

        prev_letter = ""
        prev_freq = 0

        
        while max_heap:

            curr_freq, curr_letter = heapq.heappop(max_heap)
            curr_freq += 1
            result += curr_letter
            # if prev_freq is not zero (will only run if starting)
            if prev_freq != 0:
                heapq.heappush(max_heap, (prev_freq, prev_letter))

            prev_freq,prev_letter = curr_freq, curr_letter
            

        return result
                
            


        

        