-- Deliberately does nothing. The old grants depended on each project's default privileges, so
-- "restoring" them could create access that never existed. Grant a specific privilege if one is needed.
select 1;
