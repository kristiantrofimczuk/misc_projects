import socket
import pathlib
from dataclasses import dataclass


import pygame
import pygame_gui

import sh_net
import sh_util
import sh_storage
import cl_extensions


storage_servers = sh_storage.Storage(pathlib.Path("clientdata/servers.json"), [])


@dataclass
class ServerList: pass
    #container: pygame_gui.elements.UIAutoResizingContainer

    #server_list: pygame_gui.elements.UISelectionList

    #join_button: pygame_gui.elements.UIButton
    #add_button: pygame_gui.elements.UIButton
    #edit_button: pygame_gui.elements.UIButton

@dataclass
class ConnectionFailed: pass

@dataclass
class EditServer: pass

@dataclass
class Credentials:
    net: sh_net.Net

@dataclass
class Gameplay:
    net: sh_net.Net
    #chatbox: pygame_gui.elements.UITextEntryLine


def show_server_list(ui_manager, w, h):
    ui_manager.clear_and_reset()

    server_list = pygame_gui.elements.UISelectionList(
        pygame.Rect(0, 0, w, h),
        [f"{i}. {data['name']} @ {data['address']} : {data['port']}" for i, data in enumerate(storage_servers.data)],

        ui_manager
    )

    rect = pygame.Rect(0, 0, 100, 50)


    def cb_join():
        # e.g. "13. Awesome Server @ awesomeserver.com" -> [13, " Awesome Server @ awesomeserver.com"]
        ind, _ = server_list.get_single_selection().split(".", 1)
        ind = int(ind)

        address = storage_servers.data[ind]["address"]
        port = storage_servers.data[ind]["port"]

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect( (address, port) )

            net = sh_net.Net(sock)

            show_credentials(ui_manager, w, h, net)
        except socket.error:
            show_connection_failed(ui_manager, w, h)


    jbr = rect.copy()
    jbr.bottomleft = (0, 0)
    join_button = pygame_gui.elements.UIButton(jbr, "Join", ui_manager, anchors={"bottom": "bottom"}, command=cb_join)
    join_button.disable()

    abr = rect.copy()
    abr.bottomleft = (jbr.bottomright[0], 0)
    add_button = pygame_gui.elements.UIButton(abr, "Add", ui_manager, anchors={"bottom": "bottom"},
        command=lambda: show_edit_server(ui_manager, w, h)
    )


    def cb_edit():
        ind, _ = server_list.get_single_selection().split(".", 1)
        ind = int(ind)

        show_edit_server(ui_manager, w, h, ind, storage_servers.data[ind])


    ebr = rect.copy()
    ebr.bottomleft = (abr.bottomright[0], 0)
    edit_button = pygame_gui.elements.UIButton(ebr, "Edit", ui_manager, anchors={"bottom": "bottom"}, command=cb_edit)
    edit_button.disable()


    # This is necessary because pygame_gui posts a UI_SELECTION_LIST_DROPPED_SELECTION event
    # even when you're just switching selections
    def cb_deselect(_):
        # Don't disable the buttons if we're just switching selections
        if server_list.get_single_selection(): return

        join_button.disable()
        edit_button.disable()

    def cb_select(_):
        join_button.enable()
        edit_button.enable()

    server_list.bind(pygame_gui.UI_SELECTION_LIST_DROPPED_SELECTION, cb_deselect)
    server_list.bind(pygame_gui.UI_SELECTION_LIST_NEW_SELECTION, cb_select)

    global current_menu
    #current_menu = ServerList(server_list, join_button, add_button, edit_button)
    current_menu = ServerList()


def show_connection_failed(ui_manager, w, h):
    ui_manager.clear_and_reset()

    

    global current_menu
    current_menu = ConnectionFailed()

def show_edit_server(ui_manager, w, h, server_to_edit=None, prefill_data=None):
    ui_manager.clear_and_reset()


    questionnaire = {
        "Server Name": "short_text",
        "Server Address": "short_text",
        "Port Number": "integer"
    }

    form = pygame_gui.elements.UIForm(pygame.Rect(0, 0, w, h), questionnaire, ui_manager)

    if prefill_data is not None:
        form.parsed_questionnaire["Server Name"].element.set_text(prefill_data["name"])
        form.parsed_questionnaire["Server Address"].element.set_text(prefill_data["address"])
        form.parsed_questionnaire["Port Number"].element.set_text(str(prefill_data["port"]))

    form.submit_button.set_text("Done")

    def cb_submit(e):
        new = {"name": e.form_values["Server Name"], "address": e.form_values["Server Address"], "port": e.form_values["Port Number"]}

        if server_to_edit is not None:
            storage_servers.data[server_to_edit] = new

            storage_servers.save()
            show_server_list(ui_manager, w, h)
            return
        
        storage_servers.data.append(new)

        storage_servers.save()
        show_server_list(ui_manager, w, h)


    form.bind(pygame_gui.UI_FORM_SUBMITTED, cb_submit)


    cbr = pygame.Rect(0, 0, 100, 50)
    cbr.bottomleft = (0, 0)
    cancel_button = pygame_gui.elements.UIButton(cbr, "Cancel", ui_manager, anchors={"bottom": "bottom"},
            command=lambda: show_server_list(ui_manager, w, h)
    )

    global current_menu
    current_menu = EditServer()


def show_credentials(ui_manager, w, h, net):
    ui_manager.clear_and_reset()

    login_or_signup = pygame_gui.elements.UIDropDownMenu(["Log in", "Sign up"], "Log in", pygame.Rect(0, 0, -1, -1), ui_manager)
    questionnaire = {
        "Username": "short_text",
        "Password": "short_text",
        "": login_or_signup
    }

    form = pygame_gui.elements.UIForm(pygame.Rect(0, 0, w, h), questionnaire, ui_manager)
    form.submit_button.set_text("Play!")

    def cb_submit(e):
        show_gameplay()


        net.write_string_utf8(e.form_values["Username"])

        # TODO encryption
        net.write_bytestr(e.form_values["Password"].encode("utf-8"))

        net.send({"Log in": "login", "Sign up": "signup"}[e.form_values[""]])


    form.bind(pygame_gui.UI_FORM_SUBMITTED, cb_submit)

    global current_menu
    current_menu = Credentials(net)

def show_gameplay(ui_manager, w, h, net):
    ui_manager.clear_and_reset()

    global current_menu
    current_menu = Gameplay(net)
