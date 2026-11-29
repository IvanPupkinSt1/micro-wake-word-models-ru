sudo ssh-keygen -f '/home/$USER/.ssh/known_hosts' -R '[localhost]:2222'

sudo docker run -d -v "./work:/work" -p 2222:22 --name micro-wake-word  micro-wake-word
