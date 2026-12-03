# Copyright 2024 Viindoo Technology Joint Stock Company (Viindoo)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from openupgradelib import openupgrade

from odoo.tools.sql import index_exists, make_index_name

_deleted_xml_records = [
    "base.icp_mail_bounce_alias",
    "base.icp_mail_catchall_alias",
    "base.icp_mail_default_from",
]


def _remove_old_field_indexes(env):
    """v17 names the index of a field <table>__<column>_index and has built it again:
    remove the one from v16, <table>_<column>_index
    """
    for model in env.values():
        for field in model._fields.values():
            old_index_name = f"{model._table}_{field.name}_index"
            new_index_name = make_index_name(model._table, field.name)
            if index_exists(env.cr, new_index_name):
                openupgrade.logged_query(
                    env.cr, f'DROP INDEX IF EXISTS "{old_index_name}"'
                )


@openupgrade.migrate()
def migrate(env, version):
    """Call disable_invalid_filters in every edition of openupgrade"""
    openupgrade.disable_invalid_filters(env)
    openupgrade.delete_records_safely_by_xml_id(
        env,
        _deleted_xml_records,
    )
    _remove_old_field_indexes(env)
