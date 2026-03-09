NAMING_CONVENTION: dict[str, str] = {
    'pk': 'pk_%(table_name)s',  # Primary key
    'fk': 'fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s',  # Foreign key
    'uq': 'uq_%(table_name)s_%(column_0_N_name)s',  # Unique constraint
    'ck': 'ck_%(table_name)s_%(constraint_name)s',  # Check constraint
    'ix': 'ix_%(column_0_label)s',  # Index
}
