gastheer = True
gasten = True
drank = True
chips = True

# Een feest moet minimaal gasten of een gastheer hebben.
start_condition_1 = gastheer or gasten

# Overige regels
start_condition_2 = (
    (gastheer or (gasten and chips and drank)) and
    not (chips and not drank) and
    not (gasten and not chips and not drank) and
    not (gastheer and not drank) and
    not (chips and not gasten and not gastheer and not drank)
)

if start_condition_1 and start_condition_2:
    print('Start the Party')
else:
    print('No Party')
