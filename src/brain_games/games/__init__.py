# "Склад" доступных игр, с него в соответствии с "накладной"
# (точкой входа) в движок загружаются необходимые настройки
from brain_games.games.calc import DESCRIPTION as calc_desc
from brain_games.games.calc import calculator
from brain_games.games.even import DESCRIPTION as even_desc
from brain_games.games.even import even_number
from brain_games.games.gcd import DESCRIPTION as gcd_desc
from brain_games.games.gcd import gcd
from brain_games.games.prime import DESCRIPTION as prime_desc
from brain_games.games.prime import prime
from brain_games.games.progression import DESCRIPTION as prog_desc
from brain_games.games.progression import progression_game

GAMES = {
  'even': (even_desc, even_number),
  'calc': (calc_desc, calculator),
  'gcd': (gcd_desc, gcd),
  'progression': (prog_desc, progression_game),
  'prime': (prime_desc, prime),
}

