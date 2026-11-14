# SCRIPT v1 — sd68-gitlab-outage (2026-11-14)

**Topic:** Outage: GitLab deletes a production database (Jan 31, 2017) (TOPICS.md episode 068)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "One wrong command deleted GitLab's database. Your backups might not work either." Scores 85.6 with `tools/ig/hookscore.py`.

Fact check. Source: GitLab, "Postmortem of database outage of January 31" (about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/).
- "Due to the increased load, our PostgreSQL secondary's replication process started to lag behind" (load from suspected spam); replication then broke.
- The engineer meant to wipe the secondary's data directory to re-seed it: "Unfortunately this process was executed on the primary instead." About 300 GB had been removed when it was stopped.
- Backups: "the backup procedure was using pg_dump 9.2, while our database is running PostgreSQL 9.6", so it failed; the failure emails were "rejected by the receiver" (DMARC); disk snapshots "were not enabled for any of the database servers".
- Restore: "the LVM snapshot created 6 hours before the outage". It had been taken to refresh the staging database, hence "for a staging copy".
- "GitLab.com was down for about 18 hours"; lost "at least 5000 projects, 5000 comments, and roughly 700 users". Git repositories and wikis were not affected (in the caption).
- Lesson: "nobody was responsible for testing this procedure"; "LVM snapshots are now taken every hour instead of once per 24 hours."

---

## Line 1

    One wrong command deleted GitLab's database. Your backups might not work either.

## Line 2

    January 31st, 2017. Heavy spam load made GitLab's replica database fall behind the primary.

## Line 3

    To reset the replica, an engineer wiped its data folder, but on the primary. About 300 gigabytes, gone.

## Line 4

    The regular database dumps had been failing quietly: wrong tool version, and the alert emails were rejected.

## Line 5

    What saved them: a disk snapshot made six hours earlier, for a staging copy.

## Line 6

    GitLab was down about 18 hours, and lost those six hours of data, at least five thousand projects.

## Line 7

    A backup you never restore is just a hope. Test the restore, not only the backup.

## Line 8

    Save this for your interview, and follow for part sixty-nine.
