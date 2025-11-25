import maya.cmds as cmds
import sys
import inspect
import os
from PySide2 import QtGui
import shiboken2
import maya.OpenMayaUI as mui
import  pymel.core.datatypes as dt
import pymel.core as pmel
import collections as col
from PySide2 import QtGui
from PySide2 import QtCore
from PySide2 import QtWidgets
from functools import partial
from pymel.core import toQtObject








import pymel.core.animation as pmelanim

#===========================================================================================
#
#      FEEL FREE TO SEND FEEDBACK TO louis-c.de.buf@hotmail.be
#
#===========================================================================================
from pymel.core.general import parent


def getmayawindow():
    mainwindowpointer = toQtObject("MayaWindow")
    return mainwindowpointer

def createlocator(pvector=dt.Vector(0,0,0),pname="unnamedlocator"):
    localvector=pvector
    locatorname=pname

    cmds.spaceLocator(n=locatorname,p=(0,0,0,))
    cmds.move(localvector.x,localvector.y,localvector.z)
locatorsizeglobal=1
#========================
# class with functions for locator info
#========================
class Locator:
    __loctation=dt.Vector(0,0,0)
    __name="locator"


    def __init__(self,pLocation=dt.Vector(0,0,0),pName="noname"):
        self.__location=pLocation
        self.__name=pName

    def selectobject(self):
        if cmds.objExists(self.__name):
            cmds.select(self.__name)
        else:
           string="object not instantiated"+self.__name
           print string


    def getName(self):
        return self.__name



    def getLocation(self):
        if cmds.objExists(self.__name):
            xlocation=dt.Vector(0,0,0)
            xlocation.x=cmds.getAttr(self.__name+".translateX")
            xlocation.y = cmds.getAttr(self.__name + ".translateY")
            xlocation.z = cmds.getAttr(self.__name + ".translateZ")
            return dt.Vector(xlocation)
        else:
           string="object not instantiated"+self.__name
           print string

    def makeobject(self):
        createlocator(self.__location,self.__name)
        self.scaleLocator(1)

    def moveobject(self,pVector):
        if cmds.objExists(self.__name):
            tempvector=dt.Vector(0,0,0)
            tempvector=pVector
            cmds.select(self.__name)
            cmds.move(tempvector.x,tempvector.y,tempvector.z,a=True)
        else:
            string="object not instantiated:"+self.__name
            print string
    def scaleLocator(self,pSize):
        global locatorsizeglobal
        cmds.scale(pSize*locatorsizeglobal,pSize*locatorsizeglobal,pSize*locatorsizeglobal,self.__name)


#---------------------


#toggle a button with one function
def togglebutton(pButton):
    thebutton=pButton
    if thebutton.isEnabled()==True:
        thebutton.setEnabled(False)
    else:
        thebutton.setEnabled(True)





#locatordict={"lefthip":0,"leftknee":0,"leftfoot_ankle":0,"leftfoot_toetip":0}
#!!!dictionaries are random so dont use them!!!!

#create dictionary for the locators


#========================
# class to make locators when button is clicked
#========================
fingeramount=4

class newlocatorsdict:

    __locatordict = 0
    __ismade=False
    __locatorsbuilt = False
    def makelocatorsdict(self):
        global fingeramount

        if self.__ismade==False:
            self.__locatordict=col.OrderedDict()
            self.__locatordict["leftleg_hip"]=0
            self.__locatordict["leftleg_knee"]=0
            self.__locatordict["leftfoot_ankle"]=0
            self.__locatordict["leftfoot_tip"]=0
            self.__locatordict["neck_base"]=0
            self.__locatordict["head_base"]=0
            self.__locatordict["head_top"]=0
            self.__locatordict["leftarm_shoulder"]=0
            self.__locatordict["leftarm_elbow"]=0
            self.__locatordict["leftarm_hand"]=0





            #set dictionary values according to the dictionary key.
            locatorlist=[]
            xcount=0
            for attr in self.__locatordict:
                if (attr != "neck_base" and attr != "head_base" and attr!="head_top"):
                    self. __locatordict[attr]=Locator(pName="Locator_"+str(attr))
                    self. __locatordict[attr].makeobject()
                    self.__locatordict[attr].moveobject(dt.Vector(xcount,0,0))
                    xcount+=5
                    locatorlist.append(attr)
            self.__locatordict["neck_base"]=Locator(pName="Locator_neck_base")
            self.__locatordict["neck_base"].makeobject()
            self.__locatordict["neck_base"].moveobject(dt.Vector(0, 5, 0))
            self.__locatordict["head_base"] = Locator(pName="Locator_head_base")
            self.__locatordict["head_base"].makeobject()
            self.__locatordict["head_base"].moveobject(dt.Vector(0, 7, 0))
            self.__locatordict["head_top"]=Locator(pName="Locator_head_top")
            self.__locatordict["head_top"].makeobject()
            self.__locatordict["head_top"].moveobject(dt.Vector(0,9,0))


            # make locators for the hand


            thumblist =["hand_thumbstart","hand_thumbknuckle","hand_thumbtip","hand_thumb_nub"]
            thumbcounter=0
            for attr in thumblist:
                self.__locatordict[attr] = 0
                self.__locatordict[attr] = Locator(pName="Locator_"+attr)
                self.__locatordict[attr].makeobject()
                self.__locatordict[attr].moveobject(dt.Vector(10,13,5+thumbcounter))
                self.__locatordict[attr].scaleLocator(0.3)

                thumbcounter+=1

            fingersmade = 0



            while fingersmade != 4:
                fingersmade += 1
                handnameslist=["hand_knuckle","hand_fingerpart","hand_fingertip","hand_nub"]
                positioncounter=0
                for attr in handnameslist:
                    fingeroffset=0
                    if fingersmade==2 or fingersmade==3:
                        fingeroffset=2

                    self.__locatordict[str(attr) + str(fingersmade)] = 0
                    self.__locatordict[str(attr) + str(fingersmade)]=Locator(pName="Locator_"+str(attr) + str(fingersmade))
                    self.__locatordict[str(attr) + str(fingersmade)].makeobject()
                    self.__locatordict[str(attr) + str(fingersmade)].moveobject(dt.Vector(12+fingeroffset+positioncounter,13,fingersmade))
                    self.__locatordict[str(attr) + str(fingersmade)].scaleLocator(0.3)

                    positioncounter+=1
            self.setbuildstatus(True)









            #turn on at the end
            #self.__ismade=True


        else:
            print "locators already made,close down script,delete all locators and try again"


    def selectlocator(self,pName=""):
            self.__locatordict[pName].selectobject()
            #print self.__locatordict[pName]
    def deletelocator(self,pName=""):
            self.selectlocator(pName)
            cmds.delete()
            del self.__locatordict[pName]
    def deleteAll(self):
        if self.getbuildstatus()==True:
            rememberpositions()
        cmds.select(cl=True)
        for attr in self.__locatordict:
            self.__locatordict[attr].selectobject()
            cmds.delete()
        self.__locatorsbuilt=False
    def getdictionary(self):

        return self.__locatordict
    def getbuildstatus(self):
        return self.__locatorsbuilt
    def setbuildstatus(self,pStatus):
        self.__locatorsbuilt = pStatus





mainlocatordict = newlocatorsdict()
#mainlocatordict.makelocatorsdict()

mirroraxis="Z"
spinejointamount=5

#-------------
#lock scale and translation

def lockScaleTranslate(pName):
    cmds.setAttr(pName+".translateX",k=False,l=True)
    cmds.setAttr(pName + ".translateY", k=False, l=True)
    cmds.setAttr(pName + ".translateZ", k=False, l=True)
    cmds.setAttr(pName + ".scaleX", k=False, l=True)
    cmds.setAttr(pName + ".scaleY", k=False, l=True)
    cmds.setAttr(pName + ".scaleZ", k=False, l=True)

#------------
#function for locking the spine

def spinelock(pName):
    cmds.setAttr(pName + ".scaleX", k=False, l=True)
    cmds.setAttr(pName + ".scaleY", k=False, l=True)
    cmds.setAttr(pName + ".scaleZ", k=False, l=True)
    cmds.setAttr(pName + ".translateZ", k=True, l=False)
    cmds.setAttr(pName + ".translateX", k=True, l=False)


#------------
#orient something with aimcontraint

def aimconstraintorientation(pTarget,pObject):
    cmds.select(cl=True)
    pmel.aimConstraint(pTarget, pObject)
    cmds.select(pObject)
    cmds.delete(cn=True)
    cmds.select(cl=True)

circlesizeglobal=1

#-----------
#make a circle and move it to the correct position

def makecircle(pPos, pname,pRadius=2,orientation=dt.Vector(0,1,0)):

    newcircle = pmel.circle(nr=(orientation.x,orientation.y,orientation.z),n=pname,r=pRadius*circlesizeglobal)


    cmds.select(newcircle)
    cmds.move(pPos.x, pPos.y, pPos.z, a=True)
    #cmds.makeIdentity( newcircle,apply=True, translate=True)
    #cmds.delete( newcircle,ch=True)

    #cmds.makeIdentity(pname,apply=True,translate=True)
    return newcircle


def makesquare(pPos, pname,pRadius=2,orientation=dt.Vector(0,1,0)):

    newcircle = pmel.nurbsSquare(nr=(orientation.x,orientation.y,orientation.z),n=pname,sl1=pRadius,sl2=pRadius)

    cmds.select(newcircle)
    cmds.move(pPos.x, pPos.y, pPos.z, a=True)

    #cmds.makeIdentity(pname,apply=True,translate=True)
    return newcircle

#----------
#make controller for hip based on some math

def makehipcontrol(pName,pRadius=2,pHipjoint="leftleg_hip"):
    global mirroraxis
    thedictionary=mainlocatordict.getdictionary()
    hipcontrolpos = thedictionary[pHipjoint].getLocation()
    if mirroraxis=="X":
        hipcentrepos = dt.Vector(0, hipcontrolpos.y, hipcontrolpos.z)
    else:
        hipcentrepos = dt.Vector(hipcontrolpos.x, hipcontrolpos.y, 0)
    thecircle = makecircle(hipcentrepos,pName, pRadius)
    return thecircle


#----------
#get thr translation attributes in a vector

def gettranslate(pname):
    var=dt.Vector(0,0,0)
    var.x=cmds.getAttr(pname + ".translateX")
    var.y = cmds.getAttr(pname + ".translateY")
    var.z = cmds.getAttr(pname + ".translateZ")
    return dt.Vector(var)
#---------
#freeze transforms of skeletondics

def resetlist():
    global skeletondict
    for attr in skeletondict:
        if attr[:4]=="cont" or attr[:3]=="FK_" or attr[:4]=="swiv":
            if cmds.objExists(attr):

                cmds.makeIdentity(attr, apply=True, translate=True)
                cmds.delete(attr,ch=True)

            else:
                cmds.makeIdentity(str("joint_" + attr), apply=True, translate=True)
                cmds.delete(str("joint_" + attr), ch=True)
#-------------------------
#make the hands
#-------------------------
def makeHands():
    global mainlocatordict
    locatordict=mainlocatordict.getdictionary()
    global skeletondict
    global jointradius
    aimconstraintorder=["hand_fingerpart","hand_fingertip","hand_nub"]
    thumbconstraintorder=["hand_thumbknuckle","hand_thumbtip","hand_thumb_nub"]
    attributenumber=0
    lastcreated="none"
    leftrightlist=["left","right"]
    listDeleteattibutes=[]

    for leftright in leftrightlist:
        if leftright == "right":
            for attr in locatordict:
                if attr[:4] == "hand":

                    locatorlocation = locatordict[attr].getLocation()
                    if mirroraxis == "X":
                        pmel.move(locatorlocation.x * -1, locatorlocation.y, locatorlocation.z,locatordict[attr].getName(), a=True)
                    if mirroraxis == "Z":
                            pmel.move(locatorlocation.x, locatorlocation.y, locatorlocation.z * -1, locatordict[attr].getName(), a=True)

        lastjoint = str("joint_result_" + leftright + "arm_hand")
        for attr in locatordict:
            if attr[:4]=="hand" :


                locatorlocation=locatordict[attr].getLocation()
                cmds.select(cl=True)
                skeletondict[str("joint_"+leftright + attr)] = pmel.joint(p=locatorlocation, n=str("joint_"+leftright + attr), rad=jointradius)
                cmds.select(cl=True)

                pmel.parent(str("joint_" + leftright + attr), lastjoint)

                lastjoint = str("joint_" + leftright + attr)

                if attr[-3:]=="nub" or attr[-4:-1]=="nub":
                    lastjoint = str("joint_result_" + leftright + "arm_hand")

                if attr[-3:] != "nub" and attr[-4:-1] != "nub":
                    #targetattributenumber=locatordict.index(attr)+1
                    cmds.select(cl=True)
                    skeletondict[str("controller_"+leftright+attr)]=makecircle(locatorlocation,str("controller_"+leftright+attr),1,dt.Vector(1,0,0))

                    skeletondict[str("group_" + leftright + attr)]=pmel.group(str("controller_"+leftright+attr), n=str("group_" + leftright + attr))

                    listDeleteattibutes+=[str("controller_"+leftright+attr)]

                    xyzlist=["X","Y","Z"]
                    for xyz in xyzlist:
                        pmel.expression(s="joint_"+leftright + attr+".rotate" + xyz + "=controller_"+leftright+attr+".rotate" + xyz)

                    fingernumber=attr[-1:]

                    if attr[5:10]=="thumb":
                        targetname=str("Locator_"+thumbconstraintorder[attributenumber])

                    else:
                        targetname=str("Locator_"+aimconstraintorder[attributenumber]+fingernumber)

                    aimconstraintorientation(str(targetname),str("controller_"+leftright+attr))
                    attributenumber += 1

                    if lastcreated!= "none":

                        pmel.parent(str("group_" + leftright + attr), lastcreated)

                    #pmel.parent(str("joint_"+leftright + attr), str("controller_"+leftright + attr))

                lastcreated=str("controller_"+leftright+attr)
                #print str("lastcreated = "+lastcreated)

                if attr[-5:-1]=="ckle" or attr[-5:]=="start":
                    this="empty"
                    #pmel.parent(str("controller_"+leftright+attr),str("joint_result_"+leftright+"arm_hand"))

                if attr[-3:]=="nub" or attr[-4:-1]=="nub":
                    attributenumber = 0
                    pmel.select(cl=True)
                    lastcreated="none"

        skeletondict["handgroup_"+leftright]=pmel.group("controller_"+leftright+"hand_thumbstart","controller_"+leftright+"hand_knuckle4","controller_"+leftright+"hand_knuckle3", "controller_"+leftright+"hand_knuckle2"," controller_"+leftright+"hand_knuckle1",n="handgroup_"+leftright)
        #skeletondict["handpivot_"+leftright]=pmel.group()
        pmel.xform("handgroup_"+leftright, piv=pmel.xform("joint_result_"+leftright+"arm_hand", query=True, translation=True, worldSpace=True))
        pmel.pointConstraint("joint_result_"+leftright+"arm_hand","handgroup_"+leftright)
        pmel.orientConstraint("joint_result_"+leftright+"arm_hand","handgroup_"+leftright)
        #pmel.pointConstraint(str("joint_result_" + leftright + "arm_hand"), str("FKIK_" + leftright))
        '''xyzlist=["X","Y","Z"]
        for xyz in xyzlist:
            pmel.expression(s="handgroup_"+leftright+".rotate"+xyz+"=joint_result_"+leftright+"arm_hand.rotate"+xyz)

            #pmel.expression(s="handgroup_" + leftright + ".translate" + xyz + "=joint_result_" + leftright + "arm_hand.translate" + xyz)'''
        cmds.select(cl=True)



    for attr in listDeleteattibutes:
        lockScaleTranslate(attr)
        print attr
    cmds.select(cl=True)



#-------------------------
#make the IK legs
#-------------------------

def makeIkLegs():
    global mainlocatordict
    Locatordict=mainlocatordict.getdictionary()
    global skeletondict
    skeletondict = col.OrderedDict()

    skeletondict["leftleg_hip"] = 0
    skeletondict["leftleg_knee"] = 0
    skeletondict["leftfoot_ankle"] = 0
    skeletondict["leftfoot_ball"] = 0
    skeletondict["leftfoot_tip"] = 0
    skeletondict["rightleg_hip"] = 0
    skeletondict["rightleg_knee"] = 0
    skeletondict["rightfoot_ankle"] = 0
    skeletondict["rightfoot_ball"] = 0
    skeletondict["rightfoot_tip"] = 0

    # assign the correct bones to the correct locators by name
    cmds.select(d=True)

    # basicjointlist=["leftleg_knee","leftfoot_nub","leftfoot_ankle"]

    for attr in skeletondict:
        slicedstring = attr[:4]
        if slicedstring == "left":
            for attribute in Locatordict:
                if str(attr) == str(attribute):
                    value = Locatordict[str(attr)]
                    if isinstance(value, Locator):
                        locationvar = value.getLocation()
                        skeletondict[attr] = pmel.joint(p=locationvar,
                                                        n=("joint_" + str(attr)), rad=jointradius)
                        if str(attr) == "leftfoot_tip":
                            # deselect after one leg
                            cmds.select(cl=True)

            if str(attr) == "leftfoot_ball":
                value1 = Locatordict["leftfoot_tip"].getLocation()
                value2 = Locatordict["leftfoot_ankle"].getLocation()
                value3 = dt.Vector((value1 - value2) / 2)
                endvalue = dt.Vector(value2 + value3)
                locationvar = endvalue
                skeletondict[attr] = pmel.joint(p=(locationvar.x, locationvar.y, locationvar.z),
                                                n=("joint_" + str(attr)), rad=jointradius)

        elif slicedstring == "righ":
            for attribute in Locatordict:
                rightlocatorname = "right" + str(attribute[4:])

                if str(attr) == str(rightlocatorname):
                    value = Locatordict[str(attribute)]
                    if isinstance(value, Locator):
                        locationvar = value.getLocation()
                        if mirroraxis == "X":
                            locationvar.x = locationvar.x * -1
                        else:
                            locationvar.z = locationvar.z * -1
                    skeletondict[attr] = pmel.joint(p=(locationvar.x, locationvar.y, locationvar.z),
                                                    n=("joint_" + str(attr)), rad=jointradius)
            if str(attr) == "rightfoot_ball":
                value1 = Locatordict["leftfoot_tip"].getLocation()
                value2 = Locatordict["leftfoot_ankle"].getLocation()
                if mirroraxis == "X":
                    value1.x = value1.x * -1
                    value2.x = value2.x * -1
                else:
                    value1.z = value1.z * -1
                    value2.z = value2.z * -1
                value3 = dt.Vector((value1 - value2) / 2)
                endvalue = dt.Vector(value2 + value3)
                locationvar = endvalue
                skeletondict[attr] = pmel.joint(p=(locationvar.x, locationvar.y, locationvar.z),n=("joint_" + str(attr)), rad=jointradius)
    skeletondict["controller_hip"] = makehipcontrol("controller_hip", 6)

    leftrightlist = ("left", "right")  # list to swap out names between left and right
    for attr in leftrightlist:
        # make foot contorller
        anklepos = Locatordict["leftfoot_ankle"].getLocation()
        if (attr == "right" and mirroraxis == "X"):
            anklepos.x = anklepos.x * -1
        elif (attr == "right"):
            anklepos.z = anklepos.z * -1

        # print type(leftsolepos)
        skeletondict["controller_" + str(attr) + "foot"] = makecircle(anklepos, "controller_" + str(attr) + "foot")

        # make ik handles and parent them


        skeletondict[str(attr) + "leg_Ik"] = pmel.ikHandle(n=str(attr) + "leg_Ik", sj="joint_" + str(attr) + "leg_hip", ee="joint_" + str(attr) + "foot_ankle", sol="ikRPsolver")
        skeletondict[str(attr) + "foot_Ikankle"] = pmel.ikHandle(n=str(attr) + "foot_Ikankle",sj="joint_" + str(attr) + "foot_ankle",ee="joint_" + str(attr) + "foot_ball",sol="ikSCsolver")
        skeletondict[str(attr) + "foot_Iktoe"] = pmel.ikHandle(n=str(attr) + "foot_Iktoe",sj="joint_" + str(attr) + "foot_ball",ee="joint_" + str(attr) + "foot_tip", sol="ikSCsolver")
        pmel.parent(str(attr) + "leg_Ik", "controller_" + str(attr) + "foot")
        pmel.parent(str(attr) + "foot_Ikankle", "controller_" + str(attr) + "foot")
        pmel.parent(str(attr) + "foot_Iktoe", "controller_" + str(attr) + "foot")

        # make iklookat control
        lookatvector = gettranslate("controller_" + str(attr) + "foot")
        # lookatvector.y-=2
        if mirroraxis == "X":

            lookatvector.z += 2
        else:
            lookatvector.y += 2
        skeletondict[str(attr) + "knee_lookatcontroller"] = makecircle(lookatvector,str(attr) + "knee_lookatcontroller", 0.9)
        #print lookatvector
        pmel.poleVectorConstraint(str(attr) + "knee_lookatcontroller", str(attr) + "leg_Ik")
        pmel.parent(str(attr) + "knee_lookatcontroller", "controller_" + str(attr) + "foot")

        # make groups

        skeletondict[str(attr) + "foot_pivot_heelroll"] = pmel.group(str(attr) + "foot_Ikankle", str(attr) + "leg_Ik", n=str(attr) + "foot_pivot_heelroll")
        pmel.xform(str(attr) + "foot_pivot_heelroll", piv=(gettranslate(str(attr) + "foot_Ikankle")))

        skeletondict[str(attr) + "foot_pivot_toetap"] = pmel.group(str(attr) + "foot_Ikankle", str(attr) + "foot_Iktoe", n=str(attr) + "foot_pivot_toetap")
        pmel.xform(str(attr) + "foot_pivot_toetap", piv=(gettranslate(str(attr) + "foot_Ikankle")))

        skeletondict[str(attr) + "foot_pivot_swivel"] = pmel.group(str(attr) + "foot_pivot_heelroll", str(attr) + "foot_pivot_toetap",n=str(attr) + "foot_pivot_swivel")
        pmel.xform(str(attr) + "foot_pivot_swivel", piv=(gettranslate(str(attr) + "foot_Ikankle")))

        skeletondict[str(attr) + "foot_pivot_toetip"] = pmel.group(str(attr) + "foot_pivot_swivel", n=str(attr) + "foot_pivot_toetip")
        pmel.xform(str(attr) + "foot_pivot_toetip", piv=(gettranslate(str(attr) + "foot_Iktoe")))

        skeletondict[str(attr) + "foot_pivot_ankle"] = pmel.group(str(attr) + "foot_pivot_toetip", n=str(attr) + "foot_pivot_ankle")
        pmel.xform(str(attr) + "foot_pivot_ankle", piv=(gettranslate(str(attr) + "leg_Ik")))

        addfootattributes("controller_" + str(attr) + "foot", attr)




#-------------------------
#add attributes to the foot
#-------------------------

def addfootattributes(pName,pleftright):
    pmel.select(pName)
    namedict = col.OrderedDict()
    namedict["heelroll"]=str(pleftright+"foot_pivot_heelroll.rotateZ")
    namedict["toetap"]=str(pleftright+"foot_pivot_toetap.rotateZ")
    namedict["swivelx"]=str(pleftright+"foot_pivot_swivel.rotateX")
    namedict["swivelY"]=str(pleftright+"foot_pivot_swivel.rotateY")
    namedict["anklejoint"]=str(pleftright+"foot_pivot_ankle.rotateZ")
    namedict["toetip"]=str(pleftright+"foot_pivot_toetip.rotateZ")
    for attr in namedict:
        pmel.addAttr(longName=attr ,attributeType="float",keyable=True)

        #pmel.expression()
        pmel.connectAttr(pName+"."+str(attr),namedict[attr])
        #print attr+namedict[attr]

#-------------------------
#make the spine
#-------------------------

def makespine():
    global skeletondict
    global spinejointamount


    cmds.select(cl=True)
    jointsmade = 0
    hipvector = gettranslate("controller_hip")
    neckvector = gettranslate("Locator_neck_base")
    increments = (neckvector.y - hipvector.y) / spinejointamount
    resultvector = hipvector
    while jointsmade < spinejointamount:
        jointsmade += 1
        skeletondict["joint_spine" + str(jointsmade)] = pmel.joint(p=resultvector, n="joint_spine" + str(jointsmade),
                                                                   rad=jointradius)
        resultvector.y += increments
        if jointsmade == spinejointamount:
            skeletondict["joint_spine_nub"] = pmel.joint(p=resultvector, n="joint_spine_nub", rad=jointradius)
            cmds.select(cl=True)
    if cmds.objExists("curve1"):
        cmds.rename("curve1", "curve1_renamed")

    skeletondict["spine_spline_Ik"] = pmel.ikHandle(n="spine_spline_Ik", sj="joint_spine2", ee="joint_spine_nub",sol="ikSplineSolver", pcv=False)
    cmds.select("curve1")
    curvename = "spine_spline_curve"
    skeletondict["spine_spline_curve"]="placeholder for deletion"
    cmds.rename("curve1", curvename)
    firstcontrolpoint = cmds.getAttr(str(curvename + ".cv[0]"))
    # cmds.sphere()

    # select curvepoints and then add them to a cluster, wich are controlled by circles


    #make cluster and append top and bottom circle
    cmds.select(cl=True)
    cmds.select(str(curvename + ".cv[2]"), str(curvename + ".cv[3]"))

    skeletondict["controlcluster1"] =pmel.cluster(n="controlcluster1")
    skeletondict["clustercircle_top"] = makecircle(gettranslate("spine_spline_Ik"), "clustercircle_top", 4)

    pmel.select(cl=True)
    pmel.parent("controlcluster1Handle", "clustercircle_top")
    pmel.parent("clustercircle_top", "controller_hip")

    pmel.select(cl=True)
    cmds.select(str(curvename + ".cv[0]"), str(curvename + ".cv[1]"))

    skeletondict["controlcluster2"]=pmel.cluster(n="controlcluster2")
    skeletondict["clustercircle_bot"] = makecircle(gettranslate("joint_spine1"), "clustercircle_bot", 4)

    pmel.parent("controlcluster2Handle", "clustercircle_bot")
    pmel.parent("clustercircle_bot", "controller_hip")

    #make mid spine circle
    vect1=gettranslate("Locator_neck_base")
    vect2=gettranslate("Locator_leftleg_hip")
    if mirroraxis=="X":
        vect2.x=0
    if mirroraxis=="Y":
        vect2.z=0
    midspinevector=vect2+((vect1-vect2)/2)
    skeletondict["midspinegroup"]=pmel.group("clustercircle_top",n="midspinegroup")
    pmel.xform("midspinegroup",piv=midspinevector)
    skeletondict["rotatecircle_midspine"]=makecircle(midspinevector,"rotatecircle_midspine",4)
    pmel.parent("midspinegroup","rotatecircle_midspine")
    pmel.parent("rotatecircle_midspine","clustercircle_bot")

    # scaling parent bug fix
    cmds.makeIdentity("controller_hip", apply=True, translate=True)
    cmds.delete("controller_hip", ch=True)
    pmel.parentConstraint("clustercircle_bot", "joint_spine1", mo=True)
    # pmel.parent("clustercircle_bot","controller_hip")

    #connect the rotation of the "shoulders" to the spine twist
    pmel.connectAttr("clustercircle_top.rotateY","spine_spline_Ik.twist")

    leftrightlist=["left","right"]
    for attr in leftrightlist:

        pmel.parent("joint_" + str(attr) + "leg_hip", "joint_spine1")




#-------------------------
#make the clavicle with aim constraint
#-------------------------

def makeclavicle():
    global skeletondict
    global mainlocatordict
    global jointradius



    #make clavicle
    leftrightlist=["left","right"]
    for attr in leftrightlist:
        cmds.select(cl=True)
        shoulderConnectionVertex=gettranslate("Locator_neck_base")
        nubPosition=gettranslate("Locator_leftarm_shoulder")
        if attr=="right":
            if mirroraxis == "X":
                shoulderConnectionVertex.x = shoulderConnectionVertex.x * -1
                nubPosition.x=nubPosition.x*-1
            elif mirroraxis == "Z":
                shoulderConnectionVertex.z = shoulderConnectionVertex.z * -1
                nubPosition.z=nubPosition.z*-1

        skeletondict["joint_"+attr+"clavicle"]=pmel.joint(p=shoulderConnectionVertex,n="joint_"+attr+"clavicle",rad=jointradius)
        skeletondict["joint_"+attr+"clavicle_nub"]=pmel.joint(p=nubPosition,n="joint_"+attr+"clavicle_nub",rad=jointradius)
        skeletondict["controller_"+attr+"clavicle"]=makecircle(nubPosition,"controller_"+attr+"clavicle",4,dt.Vector(1,0,0))
        pmel.aimConstraint( "controller_"+attr+"clavicle","joint_"+attr+"clavicle",mo=True)
        pmel.parent("joint_"+attr+"clavicle","joint_spine_nub")
        pmel.parent("controller_"+attr+"clavicle","Supermover_control")

        #controller_leftclavicleShape.ep[4]
    cmds.select(cl=True)


#-------------------------
#make the IK arms
#-------------------------

def makeIKarms():
    global mirroraxis
    global skeletondict
    global mainlocatordict
    global jointradius
    locatordict=mainlocatordict.getdictionary()
    leftrightlist=["left","right"]
    for leftright in leftrightlist:
        for attr in locatordict:
            namechecker=attr[:7]
            if namechecker=="leftarm":
                if leftright=="left":
                    if attr=="leftarm_hand":
                        vector1=locatordict["leftarm_elbow"].getLocation()
                        vector2=locatordict["leftarm_hand"].getLocation()
                        resultvector=(vector2-vector1)/2
                        resultvector=vector1+resultvector
                        skeletondict["joint_IK_leftarm_wrist"]=pmel.joint(p=resultvector,n="joint_IK_leftarm_wrist",rad=jointradius)
                        skeletondict["joint_IK_leftarm_hand"]=pmel.joint(p=vector2,n="joint_IK_leftarm_hand",rad=jointradius)
                        cmds.select(cl=True)

                    else:
                        locationvar=locatordict[attr].getLocation()
                        skeletondict["joint_IK_"+attr]=pmel.joint(p=locationvar,n="joint_IK_"+attr,rad=jointradius)





                else:
                    if attr == "leftarm_hand":
                        vector1 = locatordict["leftarm_elbow"].getLocation()
                        vector2 = locatordict["leftarm_hand"].getLocation()
                        resultvector = (vector2 - vector1) / 2
                        resultvector = vector1 + resultvector
                        if mirroraxis=="X":
                            vector2.x=vector2.x*-1
                            resultvector.x=resultvector.x*-1
                        if mirroraxis=="Z":
                            vector2.y=vector2.y-1
                            resultvector.z=resultvector.z*-1

                        skeletondict["joint_IK_rightarm_wrist"] = pmel.joint(p=resultvector, n="joint_IK_rightarm_wrist", rad=jointradius)
                        skeletondict["joint_IK_rightarm_hand"] = pmel.joint(p=vector2, n="joint_IK_rightarm_hand", rad=jointradius)


                        cmds.select(cl=True)
                    else:
                        if mirroraxis=="X":
                            locationvar = locatordict[attr].getLocation()
                            locationvar.x=locationvar.x*-1
                        if mirroraxis=="Z":
                            locationvar=locatordict[attr].getLocation()
                            locationvar.z=locationvar.z*-1
                        newname="right"+attr[4:]
                        skeletondict["joint_IK_" + newname] = pmel.joint(p=locationvar, n="joint_IK_" + newname, rad=jointradius)
        skeletondict["IK_"+leftright+"arm"]=pmel.ikHandle(n="IK_"+leftright+"arm",sj="joint_IK_"+leftright+"arm_shoulder",ee="joint_IK_"+leftright+"arm_wrist",sol="ikRPsolver")
        pmel.parent("joint_IK_"+leftright+"arm_shoulder","joint_"+leftright+"clavicle_nub")
        cmds.select(cl=True)
        handvector = gettranslate("Locator_leftarm_hand")
        elbowvector= gettranslate("Locator_leftarm_elbow")
        if leftright=="right":
            effectorname="effector9"
            if mirroraxis=="X":
                handvector.x=handvector.x*-1
                elbowvector.x = elbowvector.x * -1
            else:
                handvector.z=handvector.z*-1
                elbowvector.z = elbowvector.z * -1
        if leftright=="left":
            effectorname="effector8"

        cmds.move((handvector.x),(handvector.y),(handvector.z),effectorname+".scalePivot",effectorname+".rotatePivot",a=True)
        skeletondict["controller_"+leftright+"arm_IK"]=makecircle(handvector,"controller_"+leftright+"arm_IK",4)




        pmel.parent("IK_"+leftright+"arm","controller_"+leftright+"arm_IK")
        skeletondict["swivel_"+leftright+"arm_elbow"]=makecircle(elbowvector,"swivel_"+leftright+"arm_elbow")
        movevector=0
        if mirroraxis=="X":
            movevector=dt.Vector(0,0,-1)
        else:
            movevector=dt.Vector(1,0,0)
        pmel.move(movevector.x,movevector.y,movevector.z,"swivel_"+leftright+"arm_elbow",r=True)
        pmel.poleVectorConstraint("swivel_"+leftright+"arm_elbow","IK_"+leftright+"arm")
        #pmel.expression(s="joint_IK_"+leftright+"arm_wrist.rotateX=joint_IK_"+leftright+"arm_hand.rotateX /2")
        xyzlist=["X","Y","Z"]
        for xyz in xyzlist:
            if leftright=="o":
                if xyz=="X":
                    pmel.expression(s="joint_IK_"+leftright+"arm_hand.rotate"+xyz+"=controller_"+leftright+"arm_IK.rotate"+xyz)
                else:
                    pmel.expression(s="joint_IK_" + leftright + "arm_hand.rotate" + xyz + "=(controller_" + leftright + "arm_IK.rotate" + xyz+")*-1")

            else:
                pmel.expression(s="joint_IK_"+leftright+"arm_hand.rotate"+xyz+"=controller_"+leftright+"arm_IK.rotate"+xyz)

        pmel.parent("controller_"+leftright+"arm_IK","Supermover_control")
        pmel.parent("swivel_"+leftright+"arm_elbow", "Supermover_control")

        #pmel.parent("joint_IK_"+leftright+"arm_hand",)




#-------------------------
#make the resulting arms
#-------------------------

def makeResultArms():
    global jointradius
    global mainlocatordict
    global skeletondict
    locatordict=mainlocatordict.getdictionary()
    pmel.select(cl=True)
    leftrightlist=["left","right"]
    for leftright in leftrightlist:
        for attr in locatordict:
            if attr[:7]=="leftarm":
                namepiece=attr[8:]
                locationvar=locatordict[attr].getLocation()
                if leftright=="right":
                    if mirroraxis=="X":
                        locationvar.x=locationvar.x*-1
                    if mirroraxis=="Y":
                        locationvar.y=locationvar.y*-1
                if attr=="leftarm_hand":
                    vector1 = locatordict["leftarm_elbow"].getLocation()
                    vector2 = locatordict["leftarm_hand"].getLocation()
                    resultvector = (vector2 - vector1) / 2
                    resultvector = vector1 + resultvector
                    if leftright=="right":
                        if mirroraxis == "X":
                            vector2.x = vector2.x * -1
                            resultvector.x = resultvector.x * -1
                        if mirroraxis == "Z":
                            vector2.y = vector2.y - 1
                            resultvector.z = resultvector.z *  - 1
                    skeletondict["joint_result_"+leftright+"arm_wrist"]=pmel.joint(n=str("joint_result_"+leftright+"arm_wrist"),p=resultvector,rad=jointradius)
                    skeletondict["joint_result_"+leftright+"arm_hand"]=pmel.joint(n=str("joint_result_"+leftright+"arm_hand"),p=locationvar,rad=jointradius)

                    skeletondict["FKIK_"+leftright]=makecircle(vector2,"FKIK_"+leftright,8)
                    pmel.pointConstraint(str("joint_result_"+leftright+"arm_hand"),str("FKIK_"+leftright))

                    pmel.select("FKIK_"+leftright)
                    pmel.addAttr(longName="FK",attributeType="double", keyable=True,dv=1,max=1)
                    pmel.addAttr(longName="IK", attributeType="double", keyable=True, dv=1, max=1)
                else:
                    skeletondict[ "joint_result_"+leftright+"arm_"+namepiece]=pmel.joint(n="joint_result_"+leftright+"arm_"+namepiece,p=locationvar,rad=jointradius)
        #pmel.parent("joint_result_" + leftright + "arm_shoulder", "joint_" + leftright + "clavicle_nub")
        pmel.select(cl=True)

        xyzlist=["X","Y","Z"]
        partslist = ["shoulder", "elbow"]

        for parts in partslist:
            pmel.orientConstraint("joint_FK_" + leftright + "arm_" + parts,"joint_result_" + leftright + "arm_" + parts,w=0)
            pmel.orientConstraint("joint_IK_" + leftright + "arm_" + parts,"joint_result_" + leftright + "arm_" + parts)

            connectionname=str("joint_result_" + leftright + "arm_" + parts)+str("_orientConstraint1")
            fkconstraint=str("joint_FK_" + leftright + "arm_" + parts)+str("W0")
            IKconstraint = str("joint_IK_" + leftright + "arm_" + parts) + str("W1")


            pmel.connectAttr("FKIK_"+leftright+".FK",str(connectionname+"."+fkconstraint))
            pmel.connectAttr( "FKIK_" + leftright + ".IK",str(connectionname+"."+IKconstraint))
        pmel.expression(s="FKIK_" + leftright + ".IK=1-FKIK_"+leftright+".FK")
        for xyz in xyzlist:
            pmel.expression(s="joint_result_"+leftright+"arm_hand.rotate"+xyz+"=(FK_"+leftright+"arm_hand.rotate"+xyz+"*FKIK_"+leftright+".FK)+(controller_"+leftright+"arm_IK.rotate"+xyz+"*FKIK_"+leftright+".IK)")
        pmel.expression(s="joint_result_"+leftright+"arm_wrist.rotateX=joint_result_"+leftright+"arm_hand.rotateX /2")
        #THIS CAUSES CYCLE ERROR = BAD : pmel.expression(s="joint_result_" + leftright + "arm_wrist.rotateX=joint_result_" + leftright + "arm_hand.rotateX /2")

        pmel.parent("joint_result_"+leftright+"arm_shoulder", "joint_" + leftright + "clavicle_nub")



#-------------------------
#make the fk arms
#-------------------------

def makeFKarms():
    global skeletondict
    global mainlocatordict
    global jointradius
    locatordict=mainlocatordict.getdictionary()
    lastconnection="empty"
    leftrightlist=["left","right"]
    for leftright in leftrightlist:
        for attr in locatordict:
            namechecker=attr[:7]
            namepiece = attr[8:]
            if namechecker=="leftarm":



                locationvar=locatordict[attr].getLocation()
                if leftright=="right":
                    if mirroraxis == "X":
                        locationvar.x = locationvar.x * -1
                    else:
                        locationvar.z = locationvar.z - 1
                orientationvector = dt.Vector(1, 0, 0)
                if attr == "leftarm_hand":
                    orientationvector = dt.Vector(0, 1, 0)

                skeletondict[str("FK_"+leftright+"arm_"+namepiece)]=makecircle(locationvar,str("FK_"+leftright+"arm_"+namepiece),3,orientationvector)



                if attr=="leftarm_hand":
                    vector1 = locatordict["leftarm_elbow"].getLocation()
                    vector2 = locatordict["leftarm_hand"].getLocation()
                    resultvector = (vector2 - vector1) / 2
                    resultvector = vector1 + resultvector
                    if leftright == "right":
                        if mirroraxis == "X":
                            resultvector.x = resultvector.x * -1
                            vector2.x=vector2.x*-1
                        else:
                            resultvector.z = resultvector.z - 1
                            vector2.z=vector2.z*-1
                    skeletondict["joint_FK_"+leftright+"arm_wrist"]=pmel.joint(p=resultvector,n="joint_FK_"+leftright+"arm_wrist",rad=jointradius)

                    skeletondict["joint_FK_"+ leftright+"arm_hand"]=pmel.joint(p=(vector2),n="joint_FK_"+ leftright+"arm_hand",rad=jointradius)
                    pmel.parent(str("joint_FK_" + leftright + "arm_wrist"), w=True)
                    pmel.parent(str("joint_FK_"+ leftright+"arm_hand"), w=True)

                else:
                    skeletondict["joint_FK_"+ leftright+"arm_"+namepiece] = pmel.joint(p=(locationvar.x, locationvar.y, locationvar.z), n="joint_FK_"+ leftright+"arm_"+namepiece, rad=jointradius)
                    pmel.parent(str("joint_FK_"+ leftright+"arm_"+namepiece), w=True)
        cmds.select(cl=True)



            #info got from : http: // www.chrisevans3d.com / pub_blog / index.php?s = vector


    #this basically parents everything in the right order for the fk to work

    leftrightlist=["left","right"]
    for leftright in leftrightlist:
        targetlist=["joint_FK_"+leftright+"arm_elbow","joint_FK_"+leftright+"arm_hand"]
        controllerslist=["FK_"+leftright+"arm_shoulder","FK_"+leftright+"arm_elbow"]
        '''
        for attr in targetlist:
            attributeindex=targetlist.index(attr)
            aimconstraintorientation(targetlist[attributeindex],controllerslist[attributeindex])'''
        parentlist=["joint_" + leftright + "clavicle_nub","joint_FK_"+leftright+"arm_shoulder","joint_FK_"+leftright+"arm_elbow","joint_FK_"+leftright+"arm_wrist","joint_FK_"+leftright+"arm_hand"]
        parentnumber=0

        while not parentnumber==4:

            pmel.parent(parentlist[parentnumber+1],parentlist[parentnumber])


            parentnumber+=1

        cmds.select(cl=True)

        grouplist=["FK_"+leftright+"arm_shoulder","FK_"+leftright+"arm_elbow","FK_"+leftright+"arm_hand"]
        lastgroup="none"
        for attr in grouplist:

            skeletondict[str("group_"+attr)] = pmel.group(str(attr), n=str("group_"+attr))
            print str(attr)
            if lastgroup != "none":
                pmel.parent(str("group_"+attr),lastgroup)
            lastgroup=str(attr)

            xyzlist = ["X", "Y", "Z"]
            for xyz in xyzlist:

                pmel.expression(s="joint_"+attr+".rotate" + xyz + "="+attr+".rotate" + xyz)
                #pmel.expression(s="joint_FK_" + leftright + "arm_wrist.rotateX=joint_FK_" + leftright + "arm_hand.rotateX /2")


        # pmel.parent("FK_" + leftright + "arm_shoulder", "joint_" + leftright + "clavicle_nub")
        pmel.pointConstraint("joint_" + leftright + "clavicle_nub", "FK_" + leftright + "arm_shoulder")

    listDeleteattribute=["FK_leftarm_hand","FK_leftarm_elbow","FK_leftarm_shoulder","FK_rightarm_shoulder","FK_rightarm_elbow","FK_rightarm_hand"]
    for attr in listDeleteattribute:
        lockScaleTranslate(attr)


#-------------------------
#make the simple head with aim
#-------------------------

def makehead():
    global  skeletondict
    global mainlocatordict
    global jointradius
    locatordict = mainlocatordict.getdictionary()
    for attr in locatordict:
        if attr =="neck_base" or attr=="head_base" or attr=="head_top":
            locationvar=locatordict[attr].getLocation()
            skeletondict[attr]=pmel.joint(p=locationvar,n="joint_"+attr,rad=jointradius)


    necklocation=gettranslate("Locator_neck_base")
    headlocation=(gettranslate("Locator_neck_base")+gettranslate("Locator_head_top"))/2
    skeletondict["controller_neck"]=makecircle(necklocation,"controller_neck",3)
    if mirroraxis=="X":
        skeletondict["controller_head"]=makecircle(headlocation,"controller_head",6,dt.Vector(0,0,1))
        skeletondict["lookat_head"]=makecircle(headlocation+dt.Vector(0,0,5),"lookat_head",2,dt.Vector(0,0,1))
    if mirroraxis=="Z":
        skeletondict["controler_head"] = makecircle(headlocation, "controller_head", 6, dt.Vector(0, 1, 0))
        skeletondict["lookat_head"] = makecircle(headlocation + dt.Vector(5, 0, 0), "lookat_head",2,dt.Vector(1,0,0))
    pmel.orientConstraint("controller_neck","joint_neck_base")
    pmel.parent("joint_neck_base", "joint_spine_nub")
    pmel.parent("controller_neck","joint_spine_nub")
    pmel.parent("controller_neck","joint_spine_nub")
    pmel.aimConstraint("lookat_head","joint_head_base",u=dt.Vector(0,1,0))
    pmel.parent("controller_head","Supermover_control")
    pmel.parent( "lookat_head","Supermover_control")
    pmel.parent("controller_neck","controller_head")
    pmel.parent("lookat_head", "controller_head")





skeletondict=0
jointradius=1

#-------------------------
#make the supermover
#-------------------------

def makeSupermover():
    global skeletondict
    skeletondict["Supermover_control"] = makecircle(dt.Vector(0, 0, 0), "Supermover_control", 10)

    pmel.parent("controller_hip", "Supermover_control")
    pmel.parent("controller_leftfoot", "Supermover_control")
    pmel.parent("controller_rightfoot", "Supermover_control")

def lockcontrollers():
    locklist = ["FK_leftarm_shoulder"
                ,"FK_leftarm_elbow"
                ,"FK_leftarm_hand"
                ,"FK_rightarm_shoulder"
                ,"FK_rightarm_elbow"
                ,"FK_rightarm_hand"]
    for attr in locklist:
        lockScaleTranslate(attr)
    spinelocklist=["clustercircle_top","rotatecircle_midspine","clustercircle_bot"]
    for attr in spinelocklist:
        spinelock(attr)

skeletonmade=False











#-------------------------
#make the dictionary of al the bones and the controllers
#-------------------------
def makeskeletondict():

        global skeletonmade
        skeletonmade=True

        global skeletondict
        global jointradius

        #make the legs and foot controllers
        makeIkLegs()


        #make spine according to variable spinejointamount ->amount of joints the spine has
        makespine()
        makeSupermover()

        makeclavicle()
        makeIKarms()
        makeFKarms()
        makeResultArms()
        makeHands()
        makehead()
        #lockcontrollers()






        # freeze transformation and delete construction history
        #resetlist()



        #delete the locators after everything is built

        mainlocatordict.deleteAll()
        selectbones()



#-------------------
#remember the position of the locators after deleting
#-------------------


locatorpositiondictGlobal=0
def rememberpositions():
    global mainlocatordict
    global locatorpositiondictGlobal
    locatordict=mainlocatordict.getdictionary()
    positiondict=col.OrderedDict()
    for attr in locatordict:
        if attr[:4] == "hand":

            locatorlocation = locatordict[attr].getLocation()
            if mirroraxis == "X":
                pmel.move(abs(locatorlocation.x) , locatorlocation.y, locatorlocation.z, locatordict[attr].getName(),
                          a=True)
            if mirroraxis == "Z":
                pmel.move(locatorlocation.x, locatorlocation.y, abs(locatorlocation.z), locatordict[attr].getName(),
                          a=True)

    for attr in locatordict:
        positiondict[attr]=locatordict[attr].getLocation()

    locatorpositiondictGlobal=positiondict


def rebuildlocators():
    mainlocatordict.deleteAll()
    global locatorpositiondictGlobal
    mainlocatordict.makelocatorsdict()

    for attr in locatorpositiondictGlobal:
        locationvector=locatorpositiondictGlobal[attr]
        pmel.move(locationvector.x,locationvector.y,locationvector.z,"Locator_"+attr, a=True)


def selectbones():
    global skeletondict
    ikfklist=["IK","FK"]
    leftrightlist=["left","right"]


    for leftright in leftrightlist:
        for ikfk in ikfklist:
            notskeletonlist=["joint_"+ikfk+"_"+leftright+"arm_wrist"
                          ,"joint_"+ikfk+"_"+leftright+"arm_hand"
                          ,"joint_"+ikfk+"_" + leftright + "arm_shoulder"
                          , "joint_" + ikfk + "_" + leftright + "arm_elbow"]

    for attr in skeletondict:
        for attribute in notskeletonlist:
            if attr == attribute:
                break
            if attr[:5]=="joint":
                pmel.select(attr,add=True,hi=True)
                print attr



def setskinmesh():
    global bindmesh
    global newgui
    mesh=pmel.ls(selection=True)
    bindmesh=mesh[0].name()
    newgui.updatebindmesh()




bindmesh="none"
bindstate=False
def bindSelectedmesh():
    global bindstate
    global skeletondict
    global bindmesh
    if bindmesh!="none" and cmds.objExists(bindmesh):

        selectbones()
        cmds.select(bindmesh, add=True)
        pmel.bindSkin()

        bindstate=True
        print "MESH BOUND TO SKELETON"
    else:
        print "BIND MESH DOES NOT EXISTS"


def unbindSkin():
    global bindmesh
    cmds.select(cl=True)
    #selectbones()
    pmel.bindSkin(bindmesh,unbind=True)
    bindstate=False


def deleteskeleton():
    global skeletondict
    for attr in skeletondict:
        if cmds.objExists(attr):

            pmel.delete(attr)
        else:
            print str("could not be deleted"+attr)
    if cmds.objExists("mirrorplane"):
        pmel.delete("mirrorplane")




locatorsmade=False
mirrorplane=0
def deletemirrorplane(pName="mirrorplane"):
    if cmds.objExists(pName):
        cmds.select(pName)
        cmds.delete(pName)

def makemirrorplane(pAxis="X",pScale=10,pName="mirrorplane"):
    deletemirrorplane(pName)
    axisvector=dt.Vector(0,0,0)
    global mirroraxis
    if pAxis=="X":
        axisvector.x=1
        mirroraxis="X"

    else:
        axisvector.z=1
        mirroraxis="Z"



    thisplane=pmel.polyPlane(n=pName,h=pScale, w=pScale, sx=1, sy=1, ax=(axisvector.x,axisvector.y,axisvector.z))


def ajustControllerSize():
    global spineslider
    pAjustValue=spineslider.value
    global circlesizeglobal
    circlesizeglobal=pAjustValue
    print str(pAjustValue)

def ajustJointSize(pAjustValue):
    global jointradius
    jointradius=pAjustValue

spineslider=0

def calculateSwivelPos(pShoulder="shoulder",pElbow="elbow",pHand="hand"):
    cmds.select(pShoulder)
    vectorShoulder=pmel.xform(query=True, translation=True, worldSpace=True)
    cmds.select(pElbow)
    vectorElbow = pmel.xform(query=True, translation=True, worldSpace=True)
    cmds.select(pHand)
    vectorHand = pmel.xform(query=True, translation=True, worldSpace=True)

    vectorShoulder=dt.Vector(vectorShoulder[0],vectorShoulder[1],vectorShoulder[2])
    vectorElbow=dt.Vector(vectorElbow[0],vectorElbow[1],vectorElbow[2])
    vectorHand=dt.Vector(vectorHand[0],vectorHand[1],vectorHand[2])
    midVector=dt.Vector((vectorHand+vectorShoulder)/2)

    difvect=vectorElbow-midVector
    resultvector=vectorElbow+difvect



    return resultvector

def snaptoFK(pLeftright):
    if pLeftright=="right" or pLeftright=="left":
        hand=str("controller_" + pLeftright + "arm_IK")
        swivel=(str("swivel_" + pLeftright + "arm_elbow"))
        cmds.select("FK_" + pLeftright + "arm_hand")
        handlocation=pmel.xform(query=True, translation=True, worldSpace=True)
        handlocation=dt.Vector(handlocation[0],handlocation[1],handlocation[2])
        swivellocation=calculateSwivelPos("FK_" + pLeftright + "arm_shoulder","FK_" + pLeftright + "arm_elbow","FK_" + pLeftright + "arm_hand")
        pmel.move(handlocation.x,handlocation.y,handlocation.z,hand)
        cmds.select("FK_" + pLeftright + "arm_hand")
        shoulderpos=pmel.xform(query=True, translation=True, worldSpace=True)
        shoulderpos = dt.Vector(shoulderpos[0], shoulderpos[1], shoulderpos[2])
        cmds.select(swivel)
        pmel.move(swivellocation.x,swivellocation.y,swivellocation.z)
        cmds.select(cl=True)
        cmds.select("FK_" + pLeftright + "arm_hand")
        handrotation=pmel.xform(query=True, rotation=True, worldSpace=True)
        cmds.select(cl=True)
        cmds.select("controller_"+pLeftright+"arm_IK")
        pmel.xform(a=True, rotation=handrotation, worldSpace=True)



        #change orientation of hand
    else:
        print "error : snap is not left or right"



def snaptoIk(pLeftright):
    if pLeftright=="right" or pLeftright=="left":
        targetdict=col.OrderedDict()
        targetdict["FK_" + pLeftright + "arm_shoulder"] = "joint_IK_" + pLeftright + "arm_shoulder"
        targetdict["FK_" + pLeftright + "arm_elbow"] = "joint_IK_" + pLeftright + "arm_elbow"
        #targetdict["FK_leftarm_wrist"] = "joint_IK_leftarm_wrist"
        targetdict["FK_" + pLeftright + "arm_hand"] = "controller_" + pLeftright + "arm_IK"






        for attr in targetdict:

            cmds.select(cl=True)
            cmds.select(targetdict[attr])
            rotationvect=pmel.xform(query=True, rotation=True, worldSpace=True)
            cmds.select(cl=True)
            cmds.select(attr)

            pmel.xform(a=True, rotation=rotationvect, worldSpace=True)
            cmds.select(cl=True)




newgui=0


#-------------------------
#locator selector button
#-------------------------

class locatorwindowclass():
    global mainlocatordict
    __locatordict=0
    __parent=getmayawindow()
    __mainwidget=QtWidgets.QWidget()
    __Hlayout=QtWidgets.QHBoxLayout(__mainwidget)
    __mainwindow=0
    __listwidget=QtWidgets.QListWidget()
    def makewindow(self):
        self.__mainwindow=QtWidgets.QMainWindow(self.__parent)
        self.__locatordict=mainlocatordict.getdictionary()
        self.__mainwindow.setCentralWidget(self.__mainwidget)
        for attr in self.__locatordict:
            self.__listwidget.addItem(attr)

        self.__listwidget.itemClicked.connect(self.item_click)
        self.__Hlayout.addWidget(self.__listwidget)
        self.__mainwindow.show()
    def showthis(self):
        self.__mainwindow.show()
    def close(self):
        self.__mainwindow.close()
    def item_click(self,pItem):
        cmds.select(cl=True)
        cmds.select(str("Locator_"+pItem.text()))





locatorwindow=locatorwindowclass()

#=====================
#window for selecting parts of the rig
#---------------------
class selectionwindow:

    __skeletondict=skeletondict
    __parent = getmayawindow()
    __rigmainwindow=""
    __mainwidget = QtWidgets.QWidget()
    __vlayoutbox=""
    __hMainlayout=QtWidgets.QHBoxLayout(__mainwidget)
    __hleglayout=QtWidgets.QHBoxLayout()
    __vleftleglayout=QtWidgets.QVBoxLayout()
    __vrightleglayout = QtWidgets.QVBoxLayout()
    __vmidpartlayout=QtWidgets.QVBoxLayout()
    __windowmade=False
    __vrightarmlayout=QtWidgets.QVBoxLayout()
    __vleftarmlayout=QtWidgets.QVBoxLayout()
    __leftSnaplayout=QtWidgets.QHBoxLayout()
    __leftSnapFKbutton=QtWidgets.QPushButton("--> snap to FK")
    __leftSnapIKbutton = QtWidgets.QPushButton("--> snap to IK")
    __rightSnaplayout = QtWidgets.QHBoxLayout()
    __rightSnapFKbutton = QtWidgets.QPushButton("--> snap to FK")
    __rightSnapIKbutton = QtWidgets.QPushButton("--> snap to IK")


    def __init__(self):
        #global newgui
        #self.__parent=newgui.getGUI()
        self.__rigmainwindow=QtWidgets.QMainWindow(self.__parent)

    def makewindow(self):
        if self.__windowmade==False:
            global skeletondict
            global skeletonmade
            self.__rigmainwindow.setCentralWidget(self.__mainwidget)
            self.__vlayoutbox=QtWidgets.QVBoxLayout()

            spacer=QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)




            leftrightlist=["left","right"]
            for leftright in leftrightlist:
                armlist = ["controller_"+leftright+"clavicle", "FK_"+leftright+"arm_shoulder", "FK_"+leftright+"arm_elbow","swivel_"+leftright+"arm_elbow", "FK_"+leftright+"arm_hand", "controller_"+leftright+"arm_IK"]
                for attr in armlist:
                    thisbutton = rigPushButton(attr)
                    thisbutton.makebutton()

                    if leftright=="right":
                        self.__vleftarmlayout.addWidget(thisbutton.getbutton())
                    else:
                        self.__vrightarmlayout.addWidget(thisbutton.getbutton())


                leglist=["controller_"+leftright+"foot",leftright+"knee_lookatcontroller"]
                for attr in leglist:
                    thisbutton = rigPushButton(attr)
                    thisbutton.makebutton()
                    if leftright=="left":
                        self.__vrightleglayout.addWidget(thisbutton.getbutton())
                    else:
                        self.__vleftleglayout.addWidget(thisbutton.getbutton())

            midpartslist=["controller_head","controller_neck","clustercircle_top","rotatecircle_midspine","clustercircle_bot","controller_hip"]
            for attr in midpartslist:
                thisbutton = rigPushButton(attr)
                thisbutton.makebutton()
                self.__vmidpartlayout.addWidget(thisbutton.getbutton())

            self.__leftSnapFKbutton.clicked.connect(partial(snaptoFK,"right"))
            self.__leftSnapIKbutton.clicked.connect(partial(snaptoIk,"right"))
            self.__leftSnaplayout.addWidget(self.__leftSnapFKbutton)
            self.__leftSnaplayout.addWidget(self.__leftSnapIKbutton)
            self.__vleftarmlayout.addLayout(self.__leftSnaplayout)
            self.__rightSnapFKbutton.clicked.connect(partial(snaptoFK, "left"))
            self.__rightSnapIKbutton.clicked.connect(partial(snaptoIk, "left"))
            self.__rightSnaplayout.addWidget(self.__rightSnapFKbutton)
            self.__rightSnaplayout.addWidget(self.__rightSnapIKbutton)
            self.__vrightarmlayout.addLayout(self.__rightSnaplayout)

            self.__vlayoutbox.addLayout(self.__vmidpartlayout)
            self.__hleglayout.addLayout(self.__vleftleglayout)
            self.__hleglayout.addLayout(self.__vrightleglayout)
            self.__vlayoutbox.addLayout(self.__hleglayout)
            self.__hMainlayout.addLayout(self.__vleftarmlayout)
            #self.__hMainlayout.addWidget(spacer)
            self.__hMainlayout.addLayout(self.__vlayoutbox)
            #self.__hMainlayout.addWidget(spacer)
            self.__hMainlayout.addLayout(self.__vrightarmlayout)
            thislayout=QtWidgets.QVBoxLayout()
            thisbutton=rigPushButton("Supermover_control")
            thisbutton.makebutton()
            thislayout.addWidget(thisbutton.getbutton())
            self.__vlayoutbox.addLayout(thislayout)

        '''
            for attr in skeletondict:
                    if attr[:5] == "joint":
                        print attr
                        thisbutton=rigPushButton(attr)
                        thisbutton.makebutton()
                        self.__vlayoutboux.addWidget(thisbutton.getbutton())
        '''
        self.showwindow()
        self.__windowmade=True

    def showwindow(self):
        self.__rigmainwindow.show()
    def closewindow(self):
        self.__rigmainwindow.close()









def buttonselectobject(pName):
        if cmds.objExists(pName):
            cmds.select(cl=True)
            cmds.select(pName)
#====================
#class for buttons of selectionwindow
#====================

class rigPushButton:

    __name=""
    __button=""

    def __init__(self,pName):
        self.__name=pName
        self.makebutton()


    def makebutton(self):
        self.__button=QtWidgets.QPushButton(self.__name)
        self.__button.clicked.connect(partial(buttonselectobject,self.__name))



    def getbutton(self):
        return self.__button



class MAINGUI:
    __parent=getmayawindow()
    __interfacewindow = QtWidgets.QMainWindow(__parent)
    __mainwidget = QtWidgets.QWidget()  # empty widget to hold the layout
    __buttonlayout = QtWidgets.QVBoxLayout(__mainwidget)
    __locatorbutton=QtWidgets.QPushButton("build locators")
    __bonebutton=QtWidgets.QPushButton("make skeleton")
    __rebuildlocatorbutton=QtWidgets.QPushButton("rebuild locators")
    __deleteskeletonbutton=QtWidgets.QPushButton("Delete entire skeleton")
    __mirroraxis = QtWidgets.QHBoxLayout()
    __xcheckbox = QtWidgets.QRadioButton("X")
    __zcheckbox = QtWidgets.QRadioButton("Z")
    __meshlabel = QtWidgets.QLabel()
    __closebutton=QtWidgets.QPushButton("exit script")
    __selectmeshbutton=QtWidgets.QPushButton("pick mesh")
    __bindbutton=QtWidgets.QPushButton("bind skin")
    __unbindbutton=QtWidgets.QPushButton("unbind skin")
    __selecttorwindow=selectionwindow()
    __showselectionwindowbutton=QtWidgets.QPushButton("show selection window")
    __picture=QtWidgets.QLabel()

    #fn = os.path.join(os.path.dirname("__file__"), 'banner.pn')

    __bannerImage=QtGui.QPixmap(str(sys.path[1]   + "\\scripts\RMS_rigbuilder\\banner.png"))

    __controllersizelayout=QtWidgets.QHBoxLayout()
    __jointsizelayout=QtWidgets.QHBoxLayout()
    __controllersizeLabel=QtWidgets.QLabel("controller size : ")
    __controllersizeSpinbox=QtWidgets.QDoubleSpinBox()
    __joinradiusLabel=QtWidgets.QLabel("joint radius : ")
    __jointradiusSpinbox=QtWidgets.QDoubleSpinBox()
    __showwindowbutton=QtWidgets.QPushButton("view")
    __locatorsizelayout=QtWidgets.QHBoxLayout()
    __locatorsizeSpinbox=QtWidgets.QDoubleSpinBox()
    __locatorsizelabel=QtWidgets.QLabel("locator size : ")

    __selectbonesbutton=QtWidgets.QPushButton("select bones")
    __themebutton=QtWidgets.QPushButton()
    __theme=1


    def create_ui(self):

        global spineslider
        global locatorwindow



        self.__interfacewindow.setCentralWidget(self.__mainwidget)
        self.__locatorbutton.setObjectName("locatorbutton")


        self.__picture.setPixmap(QtGui.QPixmap(self.__bannerImage))
        self.__buttonlayout.addWidget(self.__picture)

        self.__bonebutton.setObjectName("bonebutton")
        togglebutton(self.__bonebutton)


        self.__rebuildlocatorbutton.setObjectName("rebuildlocatorbutton")



        self.__deleteskeletonbutton.setObjectName("deletebutton")
        togglebutton(self.__deleteskeletonbutton)




        #widget.addLayout(buttonlayout)





        locatorbuttonlayout=QtWidgets.QHBoxLayout()

        self.__showwindowbutton.setMaximumWidth(30)

        self.__showwindowbutton.clicked.connect(partial(locatorwindow.showthis))
        togglebutton(self.__showwindowbutton)






        self.__locatorbutton.clicked.connect(partial(togglebutton,self.__bonebutton))
        self.__locatorbutton.clicked.connect(mainlocatordict.makelocatorsdict)
        self.__locatorbutton.clicked.connect(partial(makemirrorplane,"X"))
        self.__locatorbutton.clicked.connect(partial(togglebutton,self.__locatorbutton))
        self.__locatorbutton.clicked.connect(partial(locatorwindow.makewindow))
        self.__locatorbutton.clicked.connect(partial(togglebutton,self.__showwindowbutton))
        locatorbuttonlayout.addWidget(self.__locatorbutton)
        locatorbuttonlayout.addWidget(self.__showwindowbutton)


        #locatorbutton.clicked.connect(makemirrorplane)
        #locatorbutton.clicked.connect(partial(mainlocatordict.selectlocator,"lefthip"))




        self.__bonebutton.clicked.connect(partial(makeskeletondict))
        #self.__bonebutton.clicked.connect(partial(togglebutton,self.__showwindowbutton))
        self.__bonebutton.clicked.connect(partial(locatorwindow.close))
        self.__bonebutton.clicked.connect(partial(togglebutton,self.__deleteskeletonbutton))
        self.__bonebutton.clicked.connect(partial(togglebutton, self.__bonebutton))

        self.__controllersizeSpinbox.valueChanged.connect(self.setcirclesize)

        self.__controllersizeSpinbox.setSingleStep(0.1)
        self.__jointradiusSpinbox.valueChanged.connect(self.setjointradius)
        self.__jointradiusSpinbox.setSingleStep(0.1)
        self.__controllersizelayout.addWidget(self.__controllersizeLabel)
        self.__controllersizelayout.addWidget(self.__controllersizeSpinbox)
        self.__jointsizelayout.addWidget(self.__joinradiusLabel)
        self.__jointsizelayout.addWidget(self.__jointradiusSpinbox)
        self.__jointradiusSpinbox.setValue(1)
        self.__controllersizeSpinbox.setValue(1)
        self.__locatorsizelayout.addWidget(self.__locatorsizelabel)
        self.__locatorsizelayout.addWidget(self.__locatorsizeSpinbox)
        self.__locatorsizeSpinbox.setSingleStep(0.1)
        self.__locatorsizeSpinbox.setValue(1)

        self.__locatorsizeSpinbox.valueChanged.connect(self.setlocatorsize)






        


        self.__deleteskeletonbutton.clicked.connect(partial(deleteskeleton))
        #self.__deleteskeletonbutton.clicked.connect(partial(togglebutton,self.__locatorbutton))

        self.__deleteskeletonbutton.clicked.connect(partial(togglebutton,self.__deleteskeletonbutton))



        # add xyz checkbox



        self.__xcheckbox.setObjectName("checkbox_X")
        self.__xcheckbox.setChecked(True)
        #makemirrorplane("X")
        self.__xcheckbox.clicked.connect(makemirrorplane)

        self.__zcheckbox.setObjectName("checkbox_Z")
        self.__zcheckbox.clicked.connect(partial(makemirrorplane,"Z"))
        # ycheckbox.setChecked(True)
        self.__mirroraxis.addWidget(self.__xcheckbox)
        self.__mirroraxis.addWidget(self.__zcheckbox)

        togglebutton(self.__zcheckbox)
        togglebutton(self.__xcheckbox)

        self.__locatorbutton.clicked.connect(partial(togglebutton, self.__xcheckbox))
        self.__locatorbutton.clicked.connect(partial(togglebutton, self.__zcheckbox))


        self.__rebuildlocatorbutton.clicked.connect(partial(rebuildlocators))
        self.__rebuildlocatorbutton.clicked.connect(partial(self.__bonebutton.setEnabled,True))



        self.__closebutton.setObjectName("theclosebutton")
        self.__closebutton.clicked.connect(self.closewindow)

        self.__buttonlayout.addLayout(locatorbuttonlayout)
        self.__buttonlayout.addLayout(self.__locatorsizelayout)
        self.__buttonlayout.addWidget(self.__bonebutton)


        self.__selectmeshbutton.clicked.connect(setskinmesh)



        self.__bindbutton.clicked.connect(partial(bindSelectedmesh))
        self.__bindbutton.clicked.connect(partial(self.checkbindstate))


        togglebutton(self.__unbindbutton)
        self.__unbindbutton.clicked.connect(partial(unbindSkin))
        self.__unbindbutton.clicked.connect(partial(togglebutton,self.__bindbutton))
        self.__unbindbutton.clicked.connect(partial(togglebutton,self.__unbindbutton))


        #self.__bindbutton.clicked.connect(partial(togglebutton, self.__bindbutton))




        self.__selecttorwindow=selectionwindow()
        self.__showselectionwindowbutton.clicked.connect(self.__selecttorwindow.makewindow)
        self.__showselectionwindowbutton.clicked.connect(self.__selecttorwindow.showwindow)
        #togglebutton(self.__showselectionwindowbutton)


        self.__meshlabel.setText(bindmesh)




        self.__buttonlayout.addLayout(self.__mirroraxis)
        self.__buttonlayout.addLayout(self.__controllersizelayout)
        self.__buttonlayout.addLayout(self.__jointsizelayout)
        self.__buttonlayout.addWidget(self.__deleteskeletonbutton)
        self.__buttonlayout.addWidget(self.__rebuildlocatorbutton)

        #self.__buttonlayout.addWidget(spineslider)
        #self.__buttonlayout.addWidget(self.__meshlabel)
        #self.__buttonlayout.addWidget(self.__selectmeshbutton)
        #self.__buttonlayout.addWidget(self.__bindbutton)
        #self.__buttonlayout.addWidget(self.__unbindbutton)

        self.__selectbonesbutton.clicked.connect(selectbones)
        self.__buttonlayout.addWidget(self.__selectbonesbutton)

        self.__buttonlayout.addWidget(self.__closebutton)
        self.__buttonlayout.addWidget(self.__showselectionwindowbutton)



        self.__themebutton=QtWidgets.QPushButton("change theme")
        self.__themebutton.clicked.connect(self.changetheme)

        self.__themebutton.setMaximumHeight(15)
        self.__themebutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__buttonlayout.addWidget(self.__themebutton)


        self.setkawaitheme()

        self.__interfacewindow.show()

    #ef getGUI(self):
        #return self.__interfacewindow

    def closewindow(self):
        self.__interfacewindow.close()

    def updatebindmesh(self):

        self.__meshlabel.setText("selected mesh : "+bindmesh)

    def setcirclesize(self):
        global circlesizeglobal
        circlesizeglobal=self.__controllersizeSpinbox.value()
    def setjointradius(self):
        global jointradius
        jointradius=self.__jointradiusSpinbox.value()
    def setlocatorsize(self):
        global locatorsizeglobal
        locatorsizeglobal=self.__locatorsizeSpinbox.value()

    def checkbindstate(self):
        global bindstate

        if bindstate==True:
            print bindstate
            self.__bindbutton.setEnabled(False)
            self.__unbindbutton.setEnabled(True)



    def changetheme(self):
        if self.__theme==1:
            self.setblacktheme()
            self.__theme=0
        else:
            self.setkawaitheme()
            self.__theme=1
            print "kawaitheme"
    def setblacktheme(self):
        theme="QPushButton:disabled {color:gray;}QPushButton{color:black;}"
        theme2="color:black"
        self.__interfacewindow.setStyleSheet(theme)
        self.__showwindowbutton.setStyleSheet(theme)
        self.__locatorbutton.setStyleSheet(theme)
        self.__rebuildlocatorbutton.setStyleSheet(theme)
        self.__closebutton.setStyleSheet(theme)
        self.__selectmeshbutton.setStyleSheet(theme)
        self.__bindbutton.setStyleSheet(theme)
        self.__unbindbutton.setStyleSheet(theme)
        self.__showselectionwindowbutton.setStyleSheet(theme)
        self.__deleteskeletonbutton.setStyleSheet(theme)
        self.__bonebutton.setStyleSheet(theme)
        self.__meshlabel.setStyleSheet(theme2)
        self.__xcheckbox.setStyleSheet(theme2)
        self.__zcheckbox.setStyleSheet(theme2)
        self.__jointradiusSpinbox.setStyleSheet(theme2)
        self.__joinradiusLabel.setStyleSheet(theme2)
        self.__controllersizeSpinbox.setStyleSheet(theme2)
        self.__controllersizeLabel.setStyleSheet(theme2)
        self.__themebutton.setStyleSheet(theme)
        self.__locatorsizeSpinbox.setStyleSheet(theme)
        self.__locatorsizelabel.setStyleSheet(theme)
        self.__picture.setPixmap("")



    def setkawaitheme(self):

        self.__showwindowbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__locatorbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__rebuildlocatorbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__closebutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__selectmeshbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__bindbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__unbindbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__showselectionwindowbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__deleteskeletonbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__bonebutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__selectbonesbutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__meshlabel.setStyleSheet("color:#833B8D")
        self.__xcheckbox.setStyleSheet("color:#833B8D")
        self.__zcheckbox.setStyleSheet("color:#833B8D")
        self.__jointradiusSpinbox.setStyleSheet("color:#833B8D")
        self.__joinradiusLabel.setStyleSheet("color:#833B8D")
        self.__controllersizeSpinbox.setStyleSheet("color:#833B8D")
        self.__controllersizeLabel.setStyleSheet("color:#833B8D")
        self.__locatorsizeSpinbox.setStyleSheet("color:#833B8D")
        self.__locatorsizelabel.setStyleSheet("color:#833B8D")
        self.__interfacewindow.setStyleSheet("background-color:#ffe8fa")
        self.__themebutton.setStyleSheet("QPushButton:disabled {color:#C58BD3;}QPushButton{color:#833B8D;}")
        self.__picture.setPixmap(self.__bannerImage)


newgui=MAINGUI()
newgui.create_ui()

print "Thank you for using 'RMS rig builder' , for contact and feedback --> louis-c.de.buf@hotmail.be"


#--.. ``-/-.`  `-:/:..``...-:--//////:-...//////////:-.--/:---:///::-------..-://--::--.-+/--:::--//..-:/:---///////:```
#::.. `::-`      `:::-`...-::--::+++++::..:/++/::--:///--::/:..-://///::::---..--::--::..--:::--..//--::/:.--:/:://+/..`
#/:..`.:-`       `-:/-.``-:::::-:++++++o//----:::::--:::---:::-...------..````.......---:oshys-`` //:://+:--://-.::/:--:
#//..---.        `--::-` .-:::::/++/+++///:---------..`..--::--````...`````` ````````.-yhNNMNNs/.`/+////::-:/::..//-.`.-
#//---.`         `--::-.```-::::/o++////--:://:-...:/++oooo::.``` ```````````  ````  /+MMMMMmhss:://////::::///--//+/..`
#//::.`         ``--::---` ..::::+++/::/::..---:+oydmNMMMMNys/-``  `  ````````````   osMMMMMdy/-:://::::/++////-.++o+://
#oo:-         ``..--::---``  --::/++/:--::--`.+yNMMMMMMMMMN+/--`` ```````` ``````    /oMMMMMdy-`..::::/::::/+:---:::::::
#oo``       ```.--``--:::..  ``-:/++/:::````osNNNNNMMMMMMMNo/   `````````````````    /+mmmmNhs-`..--::/:`` .-//::  `.:::
#--        ```..-. `-:/::--``  ``-:++/:-``:/dhsyNNMMMMMMMMNs+    ``````````````````  ::oo+shs+. .-....--:.`  .-//..````.
#         `.....-.``.-/::::..  `` .:/+:.--dm/:-oMMNMMMMNNmms+    ``````````````````  ````./y+-` --..  `.-::.`  --+/:-```
#       ``......--.``.:::::--`````` `--:++dd--.+NNmdddmddhho/    ````````````````````  .-/+o-`  .-.``````.-::.`  :://--.
#      ``.....``..-.`.-:/:---..  ```  ``--//::./hyo/:++yyyy/:   ```````````````````   `--/:.`   .-````...``.-::```.:::::
#    ``...........-..--::::----`` `````   ``---:+/-` :/ssso..  ````````````````````    ````   ``--``  ..--.``-::: `-://:
#    ``...............--:::--.--. ```.```   ``..--.--/+ss+/`        ```````````    ..``    `  ``-:``   ``-:-.``::...-/:-
#---...``............``.-::::..--.. ``....``    ``...--//::-....```     ```````    --..  ```  `.::..``   `.-:``..--.-/:-
#-:::::--.````.......``..-:::::..:-.` ``.-..``     ``......--:::-.....`   ``````````````````  .-::..-.`````.-::``:-../:-
#``..-:///::-...`````````-::://...-:.`  `.--...``  ``...........----....``  `````  ` ````     .-::-...-...```:/----.-/:-
#``....--://++//:::::::::/+::::/:`.--:.`  ``----...``  ``..---------------.`  `    ````  `  ``-:..::--......`-:::-..-/:-
#..`..--....-://+++++++++++//--///-`.-::..  ``------...``   `.-///-.--::`.:-```.---``  ``   -/::``..::....-....::..-:o/.
#o+--....---...--:::://////++::--+/:-`.-:/--   `..------....`   .-/+-..-----..`-:..`   `  `.-:::::``.-::....-..::.-+++/-
#//+//:--...--....-------::////..:/+/:.`--//:-````...---.----..`  -///..----.`      ``   `:o:...+o::..--:-.....--:/++:::
# `::++++/:---...............oo/:`-+++::..--::::-.```........-..` `./+..+//:.`    ```  `./+++/.`..+++/----:----::///++:.
#``:-`.-:/++//::--.........:/yyyo..-/s++::..--::::::--.........-...`--::oo/-``   ``  ``///::/+//-.--//++/++++:-::+/::///
#..:-   `.:+::////////+//++osooo++:.-:+o+/::--.-://////::::::::/::-.``:///``       ``::o+/:-::/+++::--::/+o/-.`.-///:-::
