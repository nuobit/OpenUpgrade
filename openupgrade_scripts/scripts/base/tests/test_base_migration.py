from odoo.tests import TransactionCase, tagged
from odoo.tools.sql import index_exists

from odoo.addons.openupgrade_framework import openupgrade_test


@openupgrade_test
@tagged("post_install")
class TestBaseMigration(TransactionCase):
    def test_field_indexes(self):
        """
        Test that we remove the index of a field from v16 only if v17 has its own
        """
        self.assertTrue(index_exists(self.env.cr, "res_partner__ref_index"))
        self.assertFalse(index_exists(self.env.cr, "res_partner_ref_index"))
        self.assertTrue(index_exists(self.env.cr, "ir_attachment_checksum_index"))
