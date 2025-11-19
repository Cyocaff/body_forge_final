import { request } from '../../api/request.js';
import {manage_event_listeners } from "../..//base/resources_management.js";
import { load_page }  from "../../base/load_page.js"
import { valid_credentials } from '../../api/auth.js';
import { manage_callbacks } from '../../base/resources_management.js';

export default async function login() {

    async function should_you_be_here(){
        if (await valid_credentials()){
            await load_page('/home');
        }
    }
    
    manage_callbacks([should_you_be_here],'set')    

    async function handle_submit(event){
        event.preventDefault();
        const username = document.getElementById('username_submit').value;
        const password = document.getElementById('password_submit').value;
        try {
            const response = await request('/login', 'POST', {username, password});
            localStorage.setItem('accessToken', response.token);
            await fill_user_data();
            await load_page('/home/33');

            
        } catch (error) {
            console.error('Error sending form data:', error);   
        }
    }
    manage_event_listeners([['submit','#login_form',handle_submit]], 'on');
    return `
    <link rel="stylesheet">
    <div style="width:80%;margin:auto;background-color:var(--background-board);color:white;border: solid 1px;">
        <center><h2 style="margin:auto;">私の宝箱へようこそ！君はユーザーならログインにして下さい</h2></center>
        <form id="login_form" class="form" style="width:fit-content;height:500px;margin:auto;display:flex;flex-direction:column;padding:10px;">
            <input type="text" id="username_submit" class="form_basic_input" name="username" placeholder="ユーザー" >
            <br>
            <input type="password" id="password_submit" class="form_basic_input" name="password" placeholder="パスワード" >
            <input type="submit" class="solid-button" style="color: white;width:40%;align-self:center;margin-top:10px;">

        </form>
    </div>
    `
}
