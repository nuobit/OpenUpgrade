env = locals().get("env")
# add a contact without a user and the partner of an archived user to a channel
# restricted to a group and to a channel without one
channel = env.ref("mail.channel_1")
channel.group_public_id = False
for channel_id in (env.ref("mail.channel_all_employees").id, channel.id):
    for partner in env.ref("base.res_partner_2") + env.ref("base.public_partner"):
        env["mail.channel.member"].create(
            {"channel_id": channel_id, "partner_id": partner.id}
        )
env.cr.commit()
