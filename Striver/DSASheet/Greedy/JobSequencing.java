
import java.util.ArrayList;
import java.util.Comparator;

class JobSequencing {
	class Job {
		int id;
		int deadline;
		int profit;

		public Job(int id, int deadline, int profit) {
			this.id = id;
			this.deadline = deadline;
			this.profit = profit;
		}
	}

	public int[] JobScheduling(int[][] Jobs) {
		ArrayList<Job> jobs = new ArrayList<>();

		for (int[] seq : Jobs) {
			jobs.add(new Job(seq[0], seq[1], seq[2]));
		}

		jobs.sort(Comparator.comparingInt((Job j) -> j.profit).reversed());

		int maxDeadline = 0;
		for (Job job : jobs) {
			maxDeadline = Math.max(maxDeadline, job.deadline);
		}

		boolean[] slots = new boolean[maxDeadline + 1];
		int noOfJobs = 0;
		int maxProfit = 0;
		// int lastTime = 0;

		for (Job job : jobs) {
			//Find a slot which can accommodate a job
			for (int time = job.deadline; time >= 1; time--) {
				if (!slots[time]) {
					slots[time] = true;
					noOfJobs++;
					maxProfit += job.profit;
					break;
				}
			}
		}

		return new int[] { noOfJobs, maxProfit };
	}
}