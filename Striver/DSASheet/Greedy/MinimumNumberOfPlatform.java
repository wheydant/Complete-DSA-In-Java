package Striver.DSASheet.Greedy;

import java.util.Arrays;

public class MinimumNumberOfPlatform {
	/*
	class Train{
		int arr;
		int dep;

		public Train(int arr, int dep){
			this.arr = arr;
			this.dep = dep;
		}
	}
		 */
}

// Online Java Compiler (Editor)
// Write and run Java online using this editor.
class Main {
	public static void main(String[] args) {
		int[] arr = {900, 945, 955, 1100, 1500, 1800};
		int[] dep = {920, 1130, 1150, 1200, 1900, 2000};

		// ArrayList<Train> trains = new ArrayList<>();

		// We can sort independently as we are concerned with only dep arrival
		int ai = 0;
		int di = 0;
		int n = arr.length;

		Arrays.sort(arr);
		Arrays.sort(dep);

		int curP = 0;
		int maxP = 0;

		while(di < n){
			if(ai < n && arr[ai] <= dep[di]){
                System.out.print("Arrived");
				curP += 1;
				ai += 1;
			}else{
                System.out.print("Departure");
				curP -= 1;
				di += 1;
			}
            // System.out.print(curP);

			maxP = Math.max(maxP, curP);
		}

		System.out.print(maxP);

	}
}
