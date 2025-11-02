Hey folks,

Do note that this is not your usual plug and play stuffs.

There are configurations that need to be done to get these scripts work.

========= SETTING UP =========

First thing first, the core of this C2 server is Discord. Hence you'll need to create a server and set up your own bot.
Once you've gotten your discord channel ID and bot token, supply them to the .env file. A reminder to keep them in a safe place as once token is compromised, your server is too :)

Next, install the required dependencies.

Finally, I've put in comments within the scripts on where you're required to update, so that they fit into your environment, appreciate if you could go through them beforehand (else it won't work).

========= RUNNING =========

1. These folders should be deploy in victim's machine: Decryption, Encryption, Target_machine, victim_data, .env file with only api key (no tokens)
2. On attacker machine, run key_server.py
3. On victim machine, run client_remote_server.py
4. You should see your bot is online in discord channel, means that it's ready to go (if everything is configured correctly)