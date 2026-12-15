-- Keep a log of any SQL queries you execute as you solve the mystery.

-- Fiftyville investigation log
-- The theft occurred on July 28, 2025, on Humphrey Street.
-- First, inspect the available tables and their columns.
SELECT name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name;

PRAGMA table_info(crime_scene_reports);
PRAGMA table_info(interviews);
PRAGMA table_info(bakery_security_logs);
PRAGMA table_info(atm_transactions);
PRAGMA table_info(bank_accounts);
PRAGMA table_info(people);
PRAGMA table_info(flights);
PRAGMA table_info(airports);
PRAGMA table_info(passengers);
PRAGMA table_info(phone_calls);

-- Find the crime scene report for Humphrey Street on the date of the theft.
SELECT *
FROM crime_scene_reports
WHERE year = 2025
  AND month = 7
  AND day = 28
  AND street = 'Humphrey Street';

-- Read interviews conducted on the day of the theft for witness clues.
SELECT name, transcript
FROM interviews
WHERE year = 2025
  AND month = 7
  AND day = 28;

-- The witnesses mention the bakery. Check cars that exited its parking lot
-- within ten minutes after the theft (10:15 through 10:25 AM).
SELECT hour, minute, activity, license_plate
FROM bakery_security_logs
WHERE year = 2025
  AND month = 7
  AND day = 28
  AND hour = 10
  AND minute BETWEEN 15 AND 25
  AND activity = 'exit'
ORDER BY hour, minute;

-- A witness saw the thief withdraw money from the Leggett Street ATM.
-- Identify people whose bank accounts were used for withdrawals there that day.
SELECT people.name, people.id, people.license_plate,
       atm_transactions.account_number, atm_transactions.amount
FROM atm_transactions
JOIN bank_accounts
  ON atm_transactions.account_number = bank_accounts.account_number
JOIN people
  ON bank_accounts.person_id = people.id
WHERE atm_transactions.year = 2025
  AND atm_transactions.month = 7
  AND atm_transactions.day = 28
  AND atm_transactions.atm_location = 'Leggett Street'
  AND atm_transactions.transaction_type = 'withdraw'
ORDER BY people.name;

-- Compare the bakery exit plates with the people identified by the ATM records.
SELECT DISTINCT people.name, people.id, people.license_plate
FROM people
JOIN bakery_security_logs
  ON people.license_plate = bakery_security_logs.license_plate
JOIN bank_accounts
  ON people.id = bank_accounts.person_id
JOIN atm_transactions
  ON bank_accounts.account_number = atm_transactions.account_number
WHERE bakery_security_logs.year = 2025
  AND bakery_security_logs.month = 7
  AND bakery_security_logs.day = 28
  AND bakery_security_logs.hour = 10
  AND bakery_security_logs.minute BETWEEN 15 AND 25
  AND bakery_security_logs.activity = 'exit'
  AND atm_transactions.year = 2025
  AND atm_transactions.month = 7
  AND atm_transactions.day = 28
  AND atm_transactions.atm_location = 'Leggett Street'
  AND atm_transactions.transaction_type = 'withdraw';

-- A witness said the thief planned to take the earliest flight out of
-- Fiftyville on July 29. Find that flight and its destination.
SELECT flights.id, flights.hour, flights.minute,
       airports.city AS destination
FROM flights
JOIN airports
  ON flights.destination_airport_id = airports.id
WHERE flights.year = 2025
  AND flights.month = 7
  AND flights.day = 29
  AND flights.origin_airport_id = (
      SELECT id
      FROM airports
      WHERE city = 'Fiftyville'
  )
ORDER BY flights.hour, flights.minute
LIMIT 1;

-- List the passengers on the earliest flight to identify possible suspects.
SELECT people.name, people.id, people.passport_number,
       people.phone_number
FROM passengers
JOIN people
  ON passengers.passport_number = people.passport_number
WHERE passengers.flight_id = (
    SELECT flights.id
    FROM flights
    JOIN airports
      ON flights.origin_airport_id = airports.id
    WHERE flights.year = 2025
      AND flights.month = 7
      AND flights.day = 29
      AND airports.city = 'Fiftyville'
    ORDER BY flights.hour, flights.minute
    LIMIT 1
)
ORDER BY people.name;

-- A witness heard the thief make a call lasting less than a minute.
-- Find short calls made on the day of the theft and identify the callers.
SELECT people.name, phone_calls.caller, phone_calls.receiver,
       phone_calls.duration
FROM phone_calls
JOIN people
  ON people.phone_number = phone_calls.caller
WHERE phone_calls.year = 2025
  AND phone_calls.month = 7
  AND phone_calls.day = 28
  AND phone_calls.duration < 60
ORDER BY people.name;

-- Check the short call made by Bruce to identify the person he contacted.
SELECT people.name, people.phone_number
FROM people
WHERE people.phone_number = (
    SELECT receiver
    FROM phone_calls
    WHERE caller = (
        SELECT phone_number
        FROM people
        WHERE name = 'Bruce'
    )
      AND year = 2025
      AND month = 7
      AND day = 28
      AND duration < 60
);

-- Final cross-check: Bruce's call, his passenger record on the earliest
-- flight, and the destination of that flight.
SELECT thief.name AS thief,
       destination.city AS escape_city,
       accomplice.name AS accomplice
FROM people AS thief
JOIN phone_calls
  ON phone_calls.caller = thief.phone_number
JOIN people AS accomplice
  ON accomplice.phone_number = phone_calls.receiver
JOIN passengers
  ON passengers.passport_number = thief.passport_number
JOIN flights
  ON flights.id = passengers.flight_id
JOIN airports AS origin
  ON origin.id = flights.origin_airport_id
JOIN airports AS destination
  ON destination.id = flights.destination_airport_id
WHERE thief.name = 'Bruce'
  AND phone_calls.year = 2025
  AND phone_calls.month = 7
  AND phone_calls.day = 28
  AND phone_calls.duration < 60
  AND flights.year = 2025
  AND flights.month = 7
  AND flights.day = 29
  AND origin.city = 'Fiftyville'
  AND flights.id = (
      SELECT id
      FROM flights
      WHERE year = 2025
        AND month = 7
        AND day = 29
        AND origin_airport_id = (
            SELECT id
            FROM airports
            WHERE city = 'Fiftyville'
        )
      ORDER BY hour, minute
      LIMIT 1
  );
