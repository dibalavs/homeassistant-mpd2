#import mpd
#from mpd.asyncio import MPDClient
from mpd import MPDClient

client = MPDClient()               # create client object
client.timeout = 5                # network timeout in seconds (floats allowed), default: None
client.idletimeout = None          # timeout for fetching the result of the idle command is handled seperately, default: None
client.connect("localhost", 6600)  # connect to localhost:6600
#print(client.listmounts())
# print(client.lsinfo())
# print()
# print(client.tagtypes())
# print()
# print(client.tagtypes())
# print()
# print(client.list("Title"))
# print()
# print(client.find("Album", 'Знаменитая собачка Соня'))
print(client.playlistinfo())

print()
print(client.playlist())
#print(client.playlistsearch("file", "evgenij_krilatov"))
#print(client.listpartitions())
print(client.listplaylists())
#client.command_list_ok_begin()
#print(client.playid(201))
#print(client.setvol(42))
print(client.status())
#print(client.stop())
print(client.stats())
print(client.currentsong())
#print(client.command_list_end())
