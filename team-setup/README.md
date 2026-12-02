# Install Research Report Delivery

Complete setup once on each computer where you want to use the plugin. Sign in to Codex with your own account. The repository is public, so you can install the plugin and receive updates without a GitHub account, invitation, or access token.

To have Codex guide you through setup on your computer, send it this message:

> Install Research Report Delivery from https://github.com/li00yang/research-delivery-plugin. Follow the setup guide to check for updates at login and daily at 10:00 a.m. local time for my user account. If Codex requires sign-in, let me complete it. After installation, confirm the plugin version and check that all three skills are available.

## Before you install

1. Install Git and the [official Codex CLI](https://developers.openai.com/codex/cli/). Check your sign-in and confirm that the CLI supports marketplace refreshes:

   ```sh
   codex login status
   codex plugin marketplace upgrade --help
   ```

   If the status says you are signed out, run `codex login` and follow the sign-in prompts.

   The macOS installer also looks for the CLI bundled with the ChatGPT or Codex desktop app. If you use the bundled CLI, use its full path in place of `codex` for the terminal commands in this guide. See [Check for updates](#check-for-updates) for an example.

   On Windows, Git and the Codex CLI must be on your PATH. After installing them, reopen PowerShell and run `git --version` and `codex --version`. If either command is unavailable, add its installation folder to your user PATH, then reopen PowerShell and check again.

2. Clone the public repository over HTTPS and enter its setup folder:

   ```sh
   git clone --branch main https://github.com/li00yang/research-delivery-plugin.git
   cd research-delivery-plugin/team-setup
   ```

## macOS

Run this command in Terminal with Python 3 installed:

```sh
python3 install-macos.py li00yang/research-delivery-plugin
```

## Windows

Run this command in Windows PowerShell using your normal user account. If your organization restricts scripts, follow its approved process for running the reviewed local file.

```powershell
powershell.exe -NoProfile -File .\install-windows.ps1 -Repository li00yang/research-delivery-plugin
```

## Linux or manual installation

To install without the scheduling scripts, run:

```sh
codex plugin marketplace add https://github.com/li00yang/research-delivery-plugin.git --ref main
codex plugin add research-report-delivery@research-delivery-team
```

Use the refresh command below whenever you want to check for updates.

## Verify and use the plugin

Once the installer finishes, open a new Codex chat and look for **Research Report Delivery** in the **Research Delivery Team** marketplace. If the marketplace does not appear, restart the desktop app and open a new chat. You can also check the CLI’s installed plugin listing:

```sh
codex plugin list --marketplace research-delivery-team --json
```

Check that `research-report-delivery` is installed and that its version matches the [current plugin manifest](../plugins/research-report-delivery/.codex-plugin/plugin.json). In the new chat, ask Codex to confirm that it can use all three skills: `consulting-slide-design`, `report-preflight-review`, and `research-deliverable-polish`.

Try “Use Research Report Delivery to review this presentation and tell me which slides need changes.” You can also ask for a skill by name. Specify any language requirements for the deliverable in your request.

## Check for updates

The macOS and Windows installers schedule checks for the current user at login and daily at 10:00 a.m. local time. The computer needs an internet connection to reach the public repository. On Windows, the daily check runs while you are signed in. To refresh immediately or retry after fixing a network issue, run:

```sh
codex plugin marketplace upgrade research-delivery-team
```

If you use the ChatGPT app’s bundled CLI on macOS and the app is installed in `/Applications`, use:

```sh
"/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex" plugin marketplace upgrade research-delivery-team
```

Open a new Codex chat after a successful refresh. If you still see the previous version, restart the desktop app and check again. You can rerun the installer on the same device with the same repository and local settings. If it reports a conflict with the marketplace source, branch, or update task, share the error with your maintainer. If you reinstall or move Codex, check which executable the update task is configured to use.

## View or stop scheduled checks

- **macOS.** Run `launchctl print "gui/$(id -u)/team.research-delivery.codex-upgrade"` in Terminal to see the job and its last exit status. To stop scheduled checks, run `launchctl bootout "gui/$(id -u)/team.research-delivery.codex-upgrade"`. In Finder, use **Go to Folder** to open `~/Library/LaunchAgents` and move `team.research-delivery.codex-upgrade.plist` to the Trash.
- **Windows.** In **Task Scheduler Library**, find the task whose name starts with `Codex research-delivery-team` and ends with your Windows user SID. Check **Last Run Result**, or right-click the task to disable or delete it. A result of `0x0` means the command exited successfully.
