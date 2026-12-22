import subprocess
import time
import datetime

def run_script(script_name, *args):
    label = f"{script_name} {' '.join(args)}".strip()
    print(f"\n{'='*60}")
    print(f"🚀 RUNNING: {label}")
    print(f"{'='*60}\n")
    try:
        subprocess.run(["python", "-m", script_name, *args], check=True)
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Error running {label}. Moving to next step...")
        return False

def main():
    start_time = time.time()
    # 1 hour 45 minutes (6300s) — leaves a 15-minute buffer before the 2-hour YAML timeout
    MAX_RUN_TIME_SECONDS = 105 * 60

    print(f"🤖 Starting Cloud Dosimetry Agent at {datetime.datetime.now()}")

    while True:
        if time.time() - start_time > MAX_RUN_TIME_SECONDS:
            print("\n⏰ 5.5 Hours reached. Stopping pipeline to save state and avoid GitHub timeout.")
            break

        print(f"\n🔄 Starting New Loop (Elapsed time: {int((time.time() - start_time)/60)} mins)")

        agent_success = run_script("pipeline.agent_queries.py")
        if not agent_success:
            print("🛑 Agent failed. We are likely completely out of API keys for today.")
            print("🛑 Stopping the pipeline to save GitHub Action minutes.")
            break

        run_script("pipeline.search_papers.py")
        run_script("pipeline.download_and_parse.py")
        run_script("pipeline.summarize_papers.py")
        run_script("grading.backfill_scores.py")
        run_script("pipeline.build_index.py", "--organize")

        print("\n🏁 Pipeline loop complete. Sleeping for 1 minute...")
        time.sleep(60)

if __name__ == "__main__":
    main()