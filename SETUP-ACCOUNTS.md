# Optional accounts for 90/10

The game works without any of this. Switch it on if you want players to sign in, keep their level, badges and stats on any phone, and share handicaps.

## 1. Create the backend (about 5 minutes)
1. Go to https://supabase.com, sign up free, and create a new project.
2. In the project, open **SQL Editor**, paste everything in the box below, and press **Run**.
3. Open **Authentication → URL Configuration** and set **Site URL** to your game address, e.g. `https://cmcneill-9010.github.io/9010/`.
4. Open **Project Settings → API** and copy the **Project URL** and the **anon public** key.

```sql
create table if not exists progress (
  user_id uuid primary key references auth.users on delete cascade,
  data jsonb not null,
  at bigint,
  updated_at timestamptz default now()
);
alter table progress enable row level security;
create policy "read own progress" on progress for select using (auth.uid() = user_id);
create policy "write own progress" on progress for insert with check (auth.uid() = user_id);
create policy "update own progress" on progress for update using (auth.uid() = user_id);

create table if not exists handicaps (
  user_id uuid primary key references auth.users on delete cascade,
  name text not null check (char_length(name) between 1 and 24),
  off numeric not null default 0,
  rounds int not null default 0,
  games int not null default 0,
  wins int not null default 0,
  updated_at timestamptz default now()
);
alter table handicaps enable row level security;
create policy "anyone can read handicaps" on handicaps for select using (true);
create policy "write own handicap" on handicaps for insert with check (auth.uid() = user_id);
create policy "update own handicap" on handicaps for update using (auth.uid() = user_id);
```

## 2. Switch it on
Edit `config.js` in this repository and replace `window.NINETY_CFG = null;` with your details:

```js
window.NINETY_CFG = { supabaseUrl: "https://YOUR-PROJECT.supabase.co", anonKey: "YOUR-ANON-KEY" };
```

The anon key is designed to sit in a public website. The rules above mean each person can only read and change their own progress, and can only change their own handicap.

## 3. What players see
In the menu, **🔑 User ID** now starts with a **Sign in** card. Players get an email link, then their progress saves to their account automatically. They set the name they play under, and their handicap joins the shared list on the front page.

To switch accounts off again, set `window.NINETY_CFG = null;`.

## Playing on separate phones
Once `config.js` has your Supabase details, the player setup screen shows **Play on separate phones**. The host taps **Host an online game** and reads out the 4-letter code; everyone else opens the game, taps **Join with a code**, and answers on their own phone. Answers go in turn order and nobody can repeat one. This needs no sign-in and no extra tables: it uses Supabase Realtime, which is on by default.
