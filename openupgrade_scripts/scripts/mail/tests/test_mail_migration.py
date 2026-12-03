from odoo.tests import TransactionCase

from odoo.addons.openupgrade_framework import openupgrade_test


@openupgrade_test
class TestMailMigration(TransactionCase):
    def test_inactive_channel_members(self):
        """
        Test that partners without an active user, other than OdooBot, leave the
        channels restricted to a group, and only those
        """
        inactive = self.env.ref("base.res_partner_2") + self.env.ref(
            "base.public_partner"
        )
        members = self.env.ref("mail.channel_all_employees").channel_member_ids
        self.assertFalse(members.partner_id & inactive)
        self.assertIn(self.env.ref("base.partner_root"), members.partner_id)
        self.assertIn(self.env.ref("base.partner_admin"), members.partner_id)
        members = self.env.ref("mail.channel_1").channel_member_ids
        self.assertEqual(members.partner_id & inactive, inactive)
